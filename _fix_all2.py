path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt"

with open(path, "r", encoding="utf-8") as f:
    content = f.read()

# Fix 1: KeyboardOptions(KeyboardType.Decimal) -> KeyboardOptions(keyboardType = KeyboardType.Decimal)
content = content.replace("KeyboardOptions(KeyboardType.Decimal)", "KeyboardOptions(keyboardType = KeyboardType.Decimal)")

# Fix 2: Icon with mixed positional/named args
# Pattern: Icon(..., contentDescription_or_label, tint = ..., Modifier.size(...))
# Fix CameraAlt
content = content.replace(
    'Icon(Icons.Outlined.CameraAlt, "拍照", tint = ForestGreen, Modifier.size(28.dp))',
    'Icon(Icons.Outlined.CameraAlt, contentDescription = "拍照", tint = ForestGreen, modifier = Modifier.size(28.dp))'
)

# Fix sync log icon
content = content.replace(
    'Icon(if (log.success) Icons.Outlined.CloudDone else Icons.Outlined.CloudUpload, null, tint = if (log.success) ForestGreen else WarmOrange, Modifier.padding(10.dp))',
    'Icon(if (log.success) Icons.Outlined.CloudDone else Icons.Outlined.CloudUpload, contentDescription = null, tint = if (log.success) ForestGreen else WarmOrange, modifier = Modifier.padding(10.dp))'
)

# Fix delete icon in ProjectCard
content = content.replace(
    'Icon(Icons.Outlined.Delete, "删除", tint = HintInk, Modifier.size(20.dp))',
    'Icon(Icons.Outlined.Delete, contentDescription = "删除", tint = HintInk, modifier = Modifier.size(20.dp))'
)

# Fix 3: Line 724 extra paren
content = content.replace(
    "Modifier.size((if (compact) 40 else 44)).dp",
    "Modifier.size((if (compact) 40 else 44).dp)"
)

# Fix 4: Check GPS OutlinedTextField at line 527
# Let me also check for any remaining { } onValueChange patterns
content = content.replace(
    "onValueChange = {}",
    "onValueChange = {}"
)  # no change needed, let me just verify this

# Also fix "拍照" IconButton usage
content = content.replace(
    'Icon(Icons.Outlined.CameraAlt, "拍照", tint = ForestGreen, Modifier.size(28.dp))',
    'Icon(Icons.Outlined.CameraAlt, contentDescription = "拍照", tint = ForestGreen, modifier = Modifier.size(28.dp))'
)

# Fix remaining Icon with content null that still has positional args
content = content.replace(
    'IconButton(onClick = { showDeleteConfirm = true }) { Icon(Icons.Outlined.Delete, "删除", tint = HintInk, Modifier.size(20.dp)) }',
    'IconButton(onClick = { showDeleteConfirm = true }) { Icon(Icons.Outlined.Delete, contentDescription = "删除", tint = HintInk, modifier = Modifier.size(20.dp)) }'
)

with open(path, "w", encoding="utf-8") as f:
    f.write(content)

print("All fixes applied:", len(content), "chars")

# Check key lines
lines = content.split("\n")
for i in [503,504,505,527,529,545,574,724,773]:
    print(f"L{i}: {lines[i-1][:120]}")
