package com.example.forestrysurvey

import android.app.Application
import com.example.forestrysurvey.data.local.AppDatabase
import com.example.forestrysurvey.data.network.SurveyApiFactory
import com.example.forestrysurvey.data.repository.AiRepository
import com.example.forestrysurvey.data.repository.ExportRepository
import com.example.forestrysurvey.data.repository.SurveyRepository
import com.example.forestrysurvey.data.repository.SyncRepository

class ForestrySurveyApplication : Application() {
    val database: AppDatabase by lazy { AppDatabase.get(this) }
    private val syncBaseUrl: String = BuildConfig.SYNC_BASE_URL
    private val api by lazy { SurveyApiFactory.create(syncBaseUrl) }

    val surveyRepository: SurveyRepository by lazy { SurveyRepository(database.surveyDao()) }
    val exportRepository: ExportRepository by lazy { ExportRepository(database.surveyDao()) }
    val syncRepository: SyncRepository by lazy { SyncRepository(database.surveyDao(), api, syncBaseUrl) }
    val aiRepository: AiRepository by lazy { AiRepository(api) }
}
