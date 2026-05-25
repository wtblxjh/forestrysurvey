package com.example.forestrysurvey.data.repository

import com.example.forestrysurvey.data.network.AiIdentifyResponse
import com.example.forestrysurvey.data.network.AiImageRequest
import com.example.forestrysurvey.data.network.SurveyApi

class AiRepository(private val api: SurveyApi) {
    suspend fun identifyTree(uri: String, latitude: Double?, longitude: Double?): AiIdentifyResponse {
        return runCatching {
            api.identifyTree(AiImageRequest(uri, latitude, longitude))
        }.getOrElse {
            AiIdentifyResponse(
                name = "疑似马尾松",
                confidence = 0.78,
                suggestion = "离线示例结果：建议补拍叶片、树皮和冠形照片后连接服务器复核。"
            )
        }
    }

    suspend fun identifyDisease(uri: String, latitude: Double?, longitude: Double?): AiIdentifyResponse {
        return runCatching {
            api.identifyDisease(AiImageRequest(uri, latitude, longitude))
        }.getOrElse {
            AiIdentifyResponse(
                name = "未发现明显病虫害",
                confidence = 0.64,
                suggestion = "离线示例结果：若叶片有斑点或枝干虫孔，请补充近景照片并同步到服务端识别。"
            )
        }
    }
}
