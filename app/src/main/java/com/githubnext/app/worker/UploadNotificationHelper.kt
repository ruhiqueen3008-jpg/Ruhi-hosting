package com.githubnext.app.worker

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.content.Context
import android.content.pm.ServiceInfo
import android.os.Build
import androidx.core.app.NotificationCompat
import androidx.work.ForegroundInfo
import com.githubnext.app.R
import dagger.hilt.android.qualifiers.ApplicationContext
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class UploadNotificationHelper @Inject constructor(
    @ApplicationContext private val context: Context,
) {
    companion object {
        const val CHANNEL_ID = "githubnext_transfers"
    }

    private val manager: NotificationManager by lazy {
        context.getSystemService(NotificationManager::class.java)
    }

    fun ensureChannel() {
        val channel = NotificationChannel(
            CHANNEL_ID,
            context.getString(R.string.upload_channel_name),
            NotificationManager.IMPORTANCE_LOW,
        ).apply {
            description = context.getString(R.string.upload_channel_description)
        }
        manager.createNotificationChannel(channel)
    }

    fun createForegroundInfo(
        notificationId: Int,
        title: String,
        content: String,
        progress: Int,
        max: Int,
        indeterminate: Boolean,
    ): ForegroundInfo {
        ensureChannel()
        val notification = buildNotification(title, content, progress, max, indeterminate, ongoing = true)
        return if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            ForegroundInfo(notificationId, notification, ServiceInfo.FOREGROUND_SERVICE_TYPE_DATA_SYNC)
        } else {
            ForegroundInfo(notificationId, notification)
        }
    }

    fun notifyCompletion(notificationId: Int, title: String, content: String) {
        ensureChannel()
        val notification = buildNotification(title, content, 100, 100, indeterminate = false, ongoing = false)
        manager.notify(notificationId, notification)
    }

    private fun buildNotification(
        title: String,
        content: String,
        progress: Int,
        max: Int,
        indeterminate: Boolean,
        ongoing: Boolean,
    ): Notification {
        return NotificationCompat.Builder(context, CHANNEL_ID)
            .setSmallIcon(android.R.drawable.stat_sys_upload)
            .setContentTitle(title)
            .setContentText(content)
            .setOngoing(ongoing)
            .setOnlyAlertOnce(true)
            .setProgress(max, progress, indeterminate)
            .build()
    }
}
