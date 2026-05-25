package com.example.forestrysurvey.data.local

import androidx.room.TypeConverter
import com.example.forestrysurvey.domain.HealthStatus
import com.example.forestrysurvey.domain.GrowthStatus
import com.example.forestrysurvey.domain.MediaType
import com.example.forestrysurvey.domain.SyncState
import com.example.forestrysurvey.domain.TaskStatus

class SurveyConverters {
    @TypeConverter fun taskStatusToString(value: TaskStatus): String = value.name
    @TypeConverter fun stringToTaskStatus(value: String): TaskStatus = TaskStatus.valueOf(value)

    @TypeConverter fun healthStatusToString(value: HealthStatus): String = value.name
    @TypeConverter fun stringToHealthStatus(value: String): HealthStatus = HealthStatus.valueOf(value)

    @TypeConverter fun growthStatusToString(value: GrowthStatus): String = value.name
    @TypeConverter fun stringToGrowthStatus(value: String): GrowthStatus = GrowthStatus.valueOf(value)

    @TypeConverter fun syncStateToString(value: SyncState): String = value.name
    @TypeConverter fun stringToSyncState(value: String): SyncState = SyncState.valueOf(value)

    @TypeConverter fun mediaTypeToString(value: MediaType): String = value.name
    @TypeConverter fun stringToMediaType(value: String): MediaType = MediaType.valueOf(value)
}
