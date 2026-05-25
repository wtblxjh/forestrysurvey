package com.example.forestrysurvey.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.outlined.DateRange
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.Icon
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
import androidx.compose.ui.unit.dp
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

@Composable
fun TaskFormDialog(onDismiss: () -> Unit, onSave: (String, String, String, Long) -> Unit) {
    var name by rememberSaveable { mutableStateOf("") }
    var area by rememberSaveable { mutableStateOf("") }
    var manager by rememberSaveable { mutableStateOf("") }
    var dateMillis by rememberSaveable { mutableStateOf(System.currentTimeMillis()) }

    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text("新建调查任务", fontWeight = FontWeight.Bold) },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                OutlinedTextField(value = name, onValueChange = { name = it }, label = { Text("任务名称") }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(value = area, onValueChange = { area = it }, label = { Text("调查区域") }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(value = manager, onValueChange = { manager = it }, label = { Text("负责人") }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(
                    value = SimpleDateFormat("yyyy-MM-dd", Locale.CHINA).format(Date(dateMillis)),
                    onValueChange = {},
                    readOnly = true,
                    label = { Text("调查日期") },
                    modifier = Modifier.fillMaxWidth(),
                    trailingIcon = { Icon(Icons.Outlined.DateRange, contentDescription = null) }
                )
            }
        },
        confirmButton = {
            val enabled = name.isNotBlank() && area.isNotBlank() && manager.isNotBlank()
            Button(onClick = { if (enabled) onSave(name, area, manager, dateMillis) }, enabled = enabled) { Text("创建") }
        },
        dismissButton = { TextButton(onClick = onDismiss) { Text("取消") } }
    )
}
