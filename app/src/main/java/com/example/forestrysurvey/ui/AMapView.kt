package com.example.forestrysurvey.ui

import android.content.Context
import android.graphics.Color as AndroidColor
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.viewinterop.AndroidView
import com.amap.api.maps.AMap
import com.amap.api.maps.CameraUpdateFactory
import com.amap.api.maps.TextureMapView
import com.amap.api.maps.model.BitmapDescriptorFactory
import com.amap.api.maps.model.LatLng
import com.amap.api.maps.model.MarkerOptions
import com.amap.api.maps.model.MyLocationStyle
import com.example.forestrysurvey.data.local.TreeEntity

data class MapMarker(
    val id: String,
    val latitude: Double,
    val longitude: Double,
    val title: String,
    val snippet: String = ""
)

@Composable
fun AMapView(
    modifier: Modifier = Modifier,
    markers: List<MapMarker> = emptyList(),
    initialLat: Double = 35.0,
    initialLng: Double = 105.0,
    zoomLevel: Float = 5f,
    showMyLocation: Boolean = true,
    onMarkerClick: ((String) -> Unit)? = null
) {
    val context = LocalContext.current
    val mapView = remember { TextureMapView(context) }

    DisposableEffect(Unit) {
        mapView.onCreate(null)
        onDispose {
            mapView.onPause()
            mapView.onDestroy()
        }
    }

    // Lifecycle-aware resume/pause
    val lifecycleOwner = androidx.lifecycle.compose.LocalLifecycleOwner.current
    DisposableEffect(lifecycleOwner) {
        val observer = androidx.lifecycle.LifecycleEventObserver { _, event ->
            when (event) {
                androidx.lifecycle.Lifecycle.Event.ON_RESUME -> mapView.onResume()
                androidx.lifecycle.Lifecycle.Event.ON_PAUSE -> mapView.onPause()
                else -> {}
            }
        }
        lifecycleOwner.lifecycle.addObserver(observer)
        onDispose { lifecycleOwner.lifecycle.removeObserver(observer) }
    }

    AndroidView(
        factory = { mapView },
        modifier = modifier,
        update = { view ->
            view.map?.let { map ->
                map.uiSettings.isZoomControlsEnabled = true
                map.uiSettings.isMyLocationButtonEnabled = true

                if (showMyLocation) {
                    val myLocationStyle = MyLocationStyle()
                    myLocationStyle.myLocationType(MyLocationStyle.LOCATION_TYPE_LOCATION_ROTATE_NO_CENTER)
                    myLocationStyle.strokeColor(AndroidColor.argb(80, 34, 139, 34))
                    myLocationStyle.radiusFillColor(AndroidColor.argb(30, 34, 139, 34))
                    map.myLocationStyle = myLocationStyle
                    map.isMyLocationEnabled = true
                }

                map.moveCamera(CameraUpdateFactory.newLatLngZoom(LatLng(initialLat, initialLng), zoomLevel))

                map.clear()
                markers.forEach { marker ->
                    val options = MarkerOptions()
                        .position(LatLng(marker.latitude, marker.longitude))
                        .title(marker.title)
                        .snippet(marker.snippet)
                        .icon(BitmapDescriptorFactory.defaultMarker(BitmapDescriptorFactory.HUE_GREEN))
                    map.addMarker(options)
                }

                map.setOnMarkerClickListener { marker ->
                    val id = markers.firstOrNull {
                        it.latitude == marker.position.latitude &&
                        it.longitude == marker.position.longitude
                    }?.id
                    if (id != null) onMarkerClick?.invoke(id)
                    true
                }
            }
        }
    )
}

fun TreeEntity.toMapMarker(): MapMarker {
    return MapMarker(
        id = id,
        latitude = latitude ?: 0.0,
        longitude = longitude ?: 0.0,
        title = species,
        snippet = "胸径: ${dbhCm}cm  树高: ${heightM}m  冠幅: ${crownWidthM}m"
    )
}
