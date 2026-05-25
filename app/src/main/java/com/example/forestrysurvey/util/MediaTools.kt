package com.example.forestrysurvey.util

import android.content.Context
import android.net.Uri
import android.os.Environment
import androidx.core.content.FileProvider
import java.io.File

object MediaTools {
    fun createImageUri(context: Context): Uri = createMediaUri(context, "Pictures", "survey-photo", ".jpg")

    fun createVideoUri(context: Context): Uri = createMediaUri(context, "Movies", "survey-video", ".mp4")

    private fun createMediaUri(context: Context, directory: String, prefix: String, suffix: String): Uri {
        val type = if (directory == "Pictures") Environment.DIRECTORY_PICTURES else Environment.DIRECTORY_MOVIES
        val dir = context.getExternalFilesDir(type) ?: File(context.filesDir, directory)
        if (!dir.exists()) dir.mkdirs()
        val file = File.createTempFile(prefix, suffix, dir)
        return FileProvider.getUriForFile(context, "${context.packageName}.fileprovider", file)
    }
}
