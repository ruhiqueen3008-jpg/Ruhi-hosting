package com.githubnext.app.data.security

import android.content.Context
import android.util.Base64
import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import com.githubnext.app.domain.model.AuthAccount
import com.google.crypto.tink.Aead
import com.google.crypto.tink.RegistryConfiguration
import com.google.crypto.tink.aead.AeadConfig
import com.google.crypto.tink.aead.AesGcmKeyManager
import com.google.crypto.tink.integration.android.AndroidKeysetManager
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.runBlocking
import kotlinx.serialization.Serializable
import kotlinx.serialization.encodeToString
import kotlinx.serialization.json.Json
import java.nio.charset.StandardCharsets
import javax.inject.Inject
import javax.inject.Singleton

private val Context.vaultDataStore: DataStore<Preferences> by preferencesDataStore(name = "githubnext_secure_vault")

@Serializable
private data class EncryptedVaultPayload(
    val activeLogin: String? = null,
    val accounts: List<AuthAccount> = emptyList(),
)

@Singleton
class TokenVault @Inject constructor(
    @ApplicationContext private val context: Context,
    private val json: Json,
) {
    private val payloadKey = stringPreferencesKey("encrypted_accounts_v1")
    private val associatedData = "githubnext_token_vault_v1".toByteArray(StandardCharsets.UTF_8)

    private val aead: Aead by lazy {
        AeadConfig.register()
        AndroidKeysetManager.Builder()
            .withSharedPref(context, "githubnext_tink_keyset", "githubnext_tink_prefs")
            .withKeyTemplate(AesGcmKeyManager.aes256GcmTemplate())
            .withMasterKeyUri("android-keystore://githubnext_master_key")
            .build()
            .keysetHandle
            .getPrimitive(RegistryConfiguration.get(), Aead::class.java)
    }

    @Volatile
    private var cachedActiveAccount: AuthAccount? = null

    val accountsFlow: Flow<List<AuthAccount>> = context.vaultDataStore.data.map { prefs ->
        decodePayload(prefs[payloadKey]).accounts
    }

    val activeAccountFlow: Flow<AuthAccount?> = context.vaultDataStore.data.map { prefs ->
        val payload = decodePayload(prefs[payloadKey])
        val active = payload.accounts.firstOrNull { it.login == payload.activeLogin }
            ?: payload.accounts.firstOrNull()
        cachedActiveAccount = active
        active
    }

    fun getActiveAccountSync(): AuthAccount? {
        cachedActiveAccount?.let { return it }
        return runBlocking {
            val prefs = context.vaultDataStore.data.first()
            val payload = decodePayload(prefs[payloadKey])
            val active = payload.accounts.firstOrNull { it.login == payload.activeLogin }
                ?: payload.accounts.firstOrNull()
            cachedActiveAccount = active
            active
        }
    }

    suspend fun saveAccount(account: AuthAccount) {
        context.vaultDataStore.edit { prefs ->
            val current = decodePayload(prefs[payloadKey])
            val updated = current.accounts.filterNot {
                it.login.equals(account.login, ignoreCase = true) && it.apiBaseUrl == account.apiBaseUrl
            } + account
            val next = EncryptedVaultPayload(activeLogin = account.login, accounts = updated)
            prefs[payloadKey] = encodePayload(next)
            cachedActiveAccount = account
        }
    }

    suspend fun switchActiveAccount(login: String) {
        context.vaultDataStore.edit { prefs ->
            val current = decodePayload(prefs[payloadKey])
            val target = current.accounts.firstOrNull { it.login == login } ?: return@edit
            val next = current.copy(activeLogin = target.login)
            prefs[payloadKey] = encodePayload(next)
            cachedActiveAccount = target
        }
    }

    suspend fun removeAccount(login: String) {
        context.vaultDataStore.edit { prefs ->
            val current = decodePayload(prefs[payloadKey])
            val remaining = current.accounts.filterNot { it.login == login }
            val nextActive = if (current.activeLogin == login) remaining.firstOrNull()?.login else current.activeLogin
            val next = EncryptedVaultPayload(activeLogin = nextActive, accounts = remaining)
            prefs[payloadKey] = encodePayload(next)
            cachedActiveAccount = remaining.firstOrNull { it.login == nextActive }
        }
    }

    suspend fun clearAll() {
        context.vaultDataStore.edit { prefs ->
            prefs.remove(payloadKey)
            cachedActiveAccount = null
        }
    }

    private fun encodePayload(payload: EncryptedVaultPayload): String {
        val raw = json.encodeToString(payload).toByteArray(StandardCharsets.UTF_8)
        val ciphertext = aead.encrypt(raw, associatedData)
        return Base64.encodeToString(ciphertext, Base64.NO_WRAP)
    }

    private fun decodePayload(encoded: String?): EncryptedVaultPayload {
        if (encoded.isNullOrBlank()) return EncryptedVaultPayload()
        return try {
            val ciphertext = Base64.decode(encoded, Base64.NO_WRAP)
            val plaintext = aead.decrypt(ciphertext, associatedData)
            json.decodeFromString<EncryptedVaultPayload>(String(plaintext, StandardCharsets.UTF_8))
        } catch (_: Exception) {
            EncryptedVaultPayload()
        }
    }
}
