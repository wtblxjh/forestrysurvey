path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt"
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

# The keyword issue: in Kotlin Compose, trailingIcon is @Composable (() -> Unit)?
# and the label parameter after onValueChange is matched via named arg.
# But maybe the issue is that the compiler can't handle the empty lambda type.
# Let me just remove this whole field and replace with a simpler Text approach.
# Actually, let me try a completely different approach - bypass the GPS readOnly field

# Replace the problematic GPS field with a simpler Text + button approach
old_block = '''                // GPS
                OutlinedTextField(value = locText, onValueChange = {_: String ->}, readOnly = true, label = { Text("GPS定位") },
                    trailingIcon = {
                        IconButton(onClick = {
                            scope.launch {
                                val loc = LocationTools.lastKnownLocation(context)
                                if (loc != null) { latitude = loc.latitude; longitude = loc.longitude
                                    locText = "${loc.latitude.format6()}, ${loc.longitude.format6()}"
                                } else { locText = "无定位权限" }
                            }
                        }) { Icon(Icons.Outlined.MyLocation, "GPS定位", tint = ForestGreen) }
                    },
                    Modifier.fillMaxWidth())'''

new_block = '''                // GPS
                Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                    OutlinedTextField(
                        value = locText,
                        onValueChange = {},
                        readOnly = true,
                        label = { Text("GPS定位") },
                        modifier = Modifier.weight(1f)
                    )
                    IconButton(onClick = {
                        scope.launch {
                            val loc = LocationTools.lastKnownLocation(context)
                            if (loc != null) {
                                latitude = loc.latitude
                                longitude = loc.longitude
                                locText = "${loc.latitude.format6()}, ${loc.longitude.format6()}"
                            } else {
                                locText = "无定位权限"
                            }
                        }
                    }) {
                        Icon(Icons.Outlined.MyLocation, contentDescription = "GPS定位", tint = ForestGreen)
                    }
                }'''

content = content.replace(old_block, new_block)

with open(path, "w", encoding="utf-8") as f:
    f.write(content)
print("GPS block replaced:", len(content), "chars")
