package com.example.forestrysurvey.util

import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.net.Uri

object ImageWatermarker {
    fun addGpsWatermark(context: Context, uri: Uri, latitude: Double?, longitude: Double?): Boolean {
        if (latitude == null || longitude == null) return false
        val bitmap = context.contentResolver.openInputStream(uri)?.use { BitmapFactory.decodeStream(it) }
            ?: return false
        val mutable = bitmap.copy(Bitmap.Config.ARGB_8888, true)
        val canvas = Canvas(mutable)
        val paint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            color = Color.WHITE
            textSize = (mutable.width * 0.035f).coerceAtLeast(28f)
            setShadowLayer(6f, 2f, 2f, Color.BLACK)
        }
        val text = "GPS ${"%.6f".format(latitude)}, ${"%.6f".format(longitude)}  ${DateFormats.dateTimeText(System.currentTimeMillis())}"
        canvas.drawText(text, 24f, mutable.height - 36f, paint)
        return context.contentResolver.openOutputStream(uri, "w")?.use { out ->
            mutable.compress(Bitmap.CompressFormat.JPEG, 92, out)
        } ?: false
    }
}
