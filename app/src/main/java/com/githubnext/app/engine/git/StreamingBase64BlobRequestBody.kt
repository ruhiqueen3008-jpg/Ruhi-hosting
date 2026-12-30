package com.githubnext.app.engine.git

import android.util.Base64
import android.util.Base64OutputStream
import okhttp3.MediaType
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.RequestBody
import okio.BufferedSink
import java.io.File
import java.io.FileInputStream
import java.io.OutputStream

/**
 * Streams {"encoding":"base64","content":"<base64>"} directly to Okio's BufferedSink
 * in 32 KB chunks without ever loading the full file or Base64 string into RAM.
 */
class StreamingBase64BlobRequestBody(
    private val file: File,
) : RequestBody() {

    private val mediaType = "application/json; charset=utf-8".toMediaType()

    override fun contentType(): MediaType = mediaType

    override fun writeTo(sink: BufferedSink) {
        sink.writeUtf8("{\"encoding\":\"base64\",\"content\":\"")

        val nonClosingStream = object : OutputStream() {
            override fun write(b: Int) {
                sink.writeByte(b)
            }

            override fun write(b: ByteArray, off: Int, len: Int) {
                sink.write(b, off, len)
            }

            override fun flush() {
                sink.flush()
            }
        }

        val b64Out = Base64OutputStream(nonClosingStream, Base64.NO_WRAP or Base64.NO_CLOSE)
        val buffer = ByteArray(32 * 1024)
        FileInputStream(file).use { fis ->
            while (true) {
                val read = fis.read(buffer)
                if (read <= 0) break
                b64Out.write(buffer, 0, read)
            }
        }
        b64Out.flush()
        b64Out.close()

        sink.writeUtf8("\"}")
        sink.flush()
    }
}
