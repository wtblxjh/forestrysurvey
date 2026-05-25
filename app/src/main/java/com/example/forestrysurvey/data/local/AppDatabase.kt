package com.example.forestrysurvey.data.local

import android.content.Context
import androidx.room.Database
import androidx.room.Room
import androidx.room.RoomDatabase
import androidx.room.TypeConverters

@Database(
    entities = [
        TaskEntity::class,
        PlotEntity::class,
        TreeEntity::class,
        MediaEntity::class,
        TrackPointEntity::class,
        OfflineMapPackageEntity::class,
        SyncLogEntity::class
    ],
    version = 2,
    exportSchema = false
)
@TypeConverters(SurveyConverters::class)
abstract class AppDatabase : RoomDatabase() {
    abstract fun surveyDao(): SurveyDao

    companion object {
        @Volatile private var instance: AppDatabase? = null

        fun get(context: Context): AppDatabase = instance ?: synchronized(this) {
            instance ?: Room.databaseBuilder(
                context.applicationContext,
                AppDatabase::class.java,
                "forestry_survey.db"
            ).fallbackToDestructiveMigration().build().also { instance = it }
        }
    }
}
