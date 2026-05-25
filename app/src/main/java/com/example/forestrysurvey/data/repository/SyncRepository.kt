package com.example.forestrysurvey.data.repository

import com.example.forestrysurvey.data.local.SurveyDao
import com.example.forestrysurvey.data.local.SyncLogEntity
import com.example.forestrysurvey.data.network.BackendDiscovery
import com.example.forestrysurvey.data.network.SyncPayload
import com.example.forestrysurvey.data.network.SurveyApi
import com.example.forestrysurvey.data.network.SurveyApiFactory
import com.example.forestrysurvey.domain.SyncState

class SyncRepository(
    private val dao: SurveyDao,
    private val api: SurveyApi,
    private val defaultBaseUrl: String
) {
    suspend fun syncAll(): Result<String> = runCatching {
        val payload = SyncPayload(
            tasks = dao.getTasksSnapshot().filterNot { it.syncState == SyncState.LOCAL_ONLY },
            plots = dao.getPlotsSnapshot().filterNot { it.syncState == SyncState.LOCAL_ONLY },
            trees = dao.getTreesSnapshot().filterNot { it.syncState == SyncState.LOCAL_ONLY },
            media = dao.getMediaSnapshot().filterNot { it.syncState == SyncState.LOCAL_ONLY },
            tracks = dao.getTrackSnapshot()
        )
        val discoveredBaseUrl = BackendDiscovery.discoverApiBaseUrl()
        val syncApi = discoveredBaseUrl?.let { SurveyApiFactory.create(it) } ?: api
        val response = syncApi.syncSurvey(payload)
        if (!response.accepted) error(response.message)
        dao.markTasksSynced()
        dao.markPlotsSynced()
        dao.markTreesSynced()
        dao.markMediaSynced()
        val endpoint = discoveredBaseUrl ?: defaultBaseUrl
        val message = "${response.message}（${endpoint.removeSuffix("/api/")}）"
        dao.addSyncLog(SyncLogEntity(message = message, success = true))
        message
    }.onFailure {
        dao.addSyncLog(SyncLogEntity(message = it.message ?: "同步失败", success = false))
    }
}
