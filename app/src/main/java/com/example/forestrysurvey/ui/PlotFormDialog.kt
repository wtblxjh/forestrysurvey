package com.example.forestrysurvey.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp

@Composable
fun PlotFormDialog(taskId: String, onDismiss: () -> Unit, onSave: (String, Double, Double, Double?, Double?, String, String, String, String) -> Unit) {
    var code by rememberSaveable { mutableStateOf("") }
    var lat by rememberSaveable { mutableStateOf("") }
    var lng by rememberSaveable { mutableStateOf("") }
    var altitude by rememberSaveable { mutableStateOf("") }
    var slope by rememberSaveable { mutableStateOf("") }
    var aspect by rememberSaveable { mutableStateOf("") }
    var soil by rememberSaveable { mutableStateOf("") }
    var vegetation by rememberSaveable { mutableStateOf("") }
    var notes by rememberSaveable { mutableStateOf("") }

    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text("新建调查样地", fontWeight = FontWeight.Bold) },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(10.dp), modifier = Modifier.verticalScroll(rememberScrollState()).heightIn(max = 480.dp)) {
                OutlinedTextField(value = code, onValueChange = { code = it }, label = { Text("样地编号") }, singleLine = true, modifier = Modifier.fillMaxWidth())
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    OutlinedTextField(value = lat, onValueChange = { lat = it }, label = { Text("纬度") }, singleLine = true, keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal), modifier = Modifier.weight(1f))
                    OutlinedTextField(value = lng, onValueChange = { lng = it }, label = { Text("经度") }, singleLine = true, keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal), modifier = Modifier.weight(1f))
                }
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    OutlinedTextField(value = altitude, onValueChange = { altitude = it }, label = { Text("海拔(m)") }, singleLine = true, keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal), modifier = Modifier.weight(1f))
                    OutlinedTextField(value = slope, onValueChange = { slope = it }, label = { Text("坡度(°)") }, singleLine = true, keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal), modifier = Modifier.weight(1f))
                }
                OutlinedTextField(value = aspect, onValueChange = { aspect = it }, label = { Text("坡向") }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(value = soil, onValueChange = { soil = it }, label = { Text("土壤类型") }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(value = vegetation, onValueChange = { vegetation = it }, label = { Text("植被类型") }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(value = notes, onValueChange = { notes = it }, label = { Text("备注") }, maxLines = 2, modifier = Modifier.fillMaxWidth())
            }
        },
        confirmButton = {
            val latD = lat.toDoubleOrNull()
            val lngD = lng.toDoubleOrNull()
            val enabled = code.isNotBlank() && latD != null && lngD != null
            Button(onClick = { if (enabled) onSave(code, latD!!, lngD!!, altitude.toDoubleOrNull(), slope.toDoubleOrNull(), aspect, soil, vegetation, notes) }, enabled = enabled) { Text("创建") }
        },
        dismissButton = { TextButton(onClick = onDismiss) { Text("取消") } }
    )
}
