package com.example.forestrysurvey.data.network

import com.example.forestrysurvey.data.local.MediaEntity
import com.example.forestrysurvey.data.local.PlotEntity
import com.example.forestrysurvey.data.local.TaskEntity
import com.example.forestrysurvey.data.local.TrackPointEntity
import com.example.forestrysurvey.data.local.TreeEntity
import com.squareup.moshi.Moshi
import com.squareup.moshi.kotlin.reflect.KotlinJsonAdapterFactory
import okhttp3.OkHttpClient
import okhttp3.logging.HttpLoggingInterceptor
import retrofit2.Retrofit
import retrofit2.converter.moshi.MoshiConverterFactory
import retrofit2.http.Body
import retrofit2.http.POST
import java.util.concurrent.TimeUnit

interface SurveyApi {
    @POST("survey/sync")
    suspend fun syncSurvey(@Body payload: SyncPayload): SyncResponse

    @POST("ai/tree-identify")
    suspend fun identifyTree(@Body request: AiImageRequest): AiIdentifyResponse

    @POST("ai/disease-identify")
    suspend fun identifyDisease(@Body request: AiImageRequest): AiIdentifyResponse
}

data class SyncPayload(
    val tasks: List<TaskEntity>,
    val plots: List<PlotEntity>,
    val trees: List<TreeEntity>,
    val media: List<MediaEntity>,
    val tracks: List<TrackPointEntity>,
    val clientTimeMillis: Long = System.currentTimeMillis()
)

data class SyncResponse(
    val accepted: Boolean,
    val message: String = "同步完成",
    val resumeToken: String? = null
)

data class AiImageRequest(
    val imageUri: String,
    val latitude: Double? = null,
    val longitude: Double? = null
)

data class AiIdentifyResponse(
    val name: String,
    val confidence: Double,
    val suggestion: String
)

object SurveyApiFactory {
    fun create(baseUrl: String): SurveyApi {
        val logger = HttpLoggingInterceptor().apply {
            level = HttpLoggingInterceptor.Level.BASIC
        }
        val client = OkHttpClient.Builder()
            .connectTimeout(20, TimeUnit.SECONDS)
            .readTimeout(60, TimeUnit.SECONDS)
            .writeTimeout(60, TimeUnit.SECONDS)
            .addInterceptor(logger)
            .build()
        val moshi = Moshi.Builder()
            .add(KotlinJsonAdapterFactory())
            .build()

        return Retrofit.Builder()
            .baseUrl(baseUrl)
            .client(client)
            .addConverterFactory(MoshiConverterFactory.create(moshi))
            .build()
            .create(SurveyApi::class.java)
    }
}
