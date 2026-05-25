package com.example.forestrysurvey

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.lifecycle.viewmodel.compose.viewModel
import com.example.forestrysurvey.ui.ForestrySurveyApp
import com.example.forestrysurvey.ui.ForestrySurveyTheme
import com.example.forestrysurvey.ui.SurveyViewModel
import com.example.forestrysurvey.ui.SurveyViewModelFactory

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            val application = application as ForestrySurveyApplication
            val viewModel: SurveyViewModel = viewModel(factory = SurveyViewModelFactory(application))
            ForestrySurveyTheme {
                ForestrySurveyApp(viewModel)
            }
        }
    }
}
