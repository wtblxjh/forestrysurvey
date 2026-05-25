package com.example.forestrysurvey.util

import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

object DateFormats {
    private val dayFormat = SimpleDateFormat("yyyy-MM-dd", Locale.CHINA)
    private val dateTimeFormat = SimpleDateFormat("yyyy-MM-dd HH:mm", Locale.CHINA)

    fun todayText(): String = dayFormat.format(Date())

    fun dayText(millis: Long): String = dayFormat.format(Date(millis))

    fun dateTimeText(millis: Long): String = dateTimeFormat.format(Date(millis))

    fun parseDayOrNow(text: String): Long = runCatching {
        dayFormat.parse(text.trim())?.time ?: System.currentTimeMillis()
    }.getOrElse { System.currentTimeMillis() }
}
