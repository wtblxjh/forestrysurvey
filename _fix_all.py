import re

path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt"

with open(path, "r", encoding="utf-8") as f:
    content = f.read()

# Fix 1: compact.takeIf { it }?.let { 40 } ?: 44
content = content.replace(
    "compact.takeIf { it }?.let { 40 } ?: 44",
    "(if (compact) 40 else 44)"
)

# Fix 2: OUTFIELD TextField with lambdas - ensure named params for onValueChange
# Pattern: OutlinedTextField(varname, { varname = it }, ...)
# Fix all these cases to use explicit named parameters

# Fix login dialog fields
content = content.replace(
    'OutlinedTextField(phone, { phone = it }, label = { Text("手机号") }, singleLine = true, Modifier.fillMaxWidth())',
    'OutlinedTextField(value = phone, onValueChange = { phone = it }, label = { Text("手机号") }, singleLine = true, modifier = Modifier.fillMaxWidth())'
)
content = content.replace(
    'OutlinedTextField(code, { code = it }, label = { Text("验证码") }, singleLine = true, Modifier.fillMaxWidth())',
    'OutlinedTextField(value = code, onValueChange = { code = it }, label = { Text("验证码") }, singleLine = true, modifier = Modifier.fillMaxWidth())'
)

# Fix project form dialog fields
content = content.replace(
    'OutlinedTextField(name, { name = it }, label = { Text("项目名称") }, singleLine = true, Modifier.fillMaxWidth())',
    'OutlinedTextField(value = name, onValueChange = { name = it }, label = { Text("项目名称") }, singleLine = true, modifier = Modifier.fillMaxWidth())'
)
content = content.replace(
    'OutlinedTextField(area, { area = it }, label = { Text("调查区域") }, singleLine = true, Modifier.fillMaxWidth())',
    'OutlinedTextField(value = area, onValueChange = { area = it }, label = { Text("调查区域") }, singleLine = true, modifier = Modifier.fillMaxWidth())'
)
content = content.replace(
    'OutlinedTextField(manager, { manager = it }, label = { Text("负责人") }, singleLine = true, Modifier.fillMaxWidth())',
    'OutlinedTextField(value = manager, onValueChange = { manager = it }, label = { Text("负责人") }, singleLine = true, modifier = Modifier.fillMaxWidth())'
)

# Fix tree form dialog fields
content = content.replace(
    'OutlinedTextField(species, { species = it }, label = { Text("树种") }, singleLine = true, Modifier.fillMaxWidth())',
    'OutlinedTextField(value = species, onValueChange = { species = it }, label = { Text("树种") }, singleLine = true, modifier = Modifier.fillMaxWidth())'
)
content = content.replace(
    'OutlinedTextField(dbh, { dbh = it }, label = { Text("胸径 (cm)") }, singleLine = true, keyboardOptions = KeyboardOptions(KeyboardType.Decimal), Modifier.weight(1f))',
    'OutlinedTextField(value = dbh, onValueChange = { dbh = it }, label = { Text("胸径 (cm)") }, singleLine = true, keyboardOptions = KeyboardOptions(KeyboardType.Decimal), modifier = Modifier.weight(1f))'
)
content = content.replace(
    'OutlinedTextField(height, { height = it }, label = { Text("树高 (m)") }, singleLine = true, keyboardOptions = KeyboardOptions(KeyboardType.Decimal), Modifier.weight(1f))',
    'OutlinedTextField(value = height, onValueChange = { height = it }, label = { Text("树高 (m)") }, singleLine = true, keyboardOptions = KeyboardOptions(KeyboardType.Decimal), modifier = Modifier.weight(1f))'
)
content = content.replace(
    'OutlinedTextField(crown, { crown = it }, label = { Text("冠幅 (m)") }, singleLine = true, keyboardOptions = KeyboardOptions(KeyboardType.Decimal), Modifier.weight(1f))',
    'OutlinedTextField(value = crown, onValueChange = { crown = it }, label = { Text("冠幅 (m)") }, singleLine = true, keyboardOptions = KeyboardOptions(KeyboardType.Decimal), modifier = Modifier.weight(1f))'
)

# Fix empty onValueChange in GPS field
content = content.replace(
    'OutlinedTextField(locText, { }, readOnly = true, label = { Text("GPS定位") },',
    'OutlinedTextField(value = locText, onValueChange = {}, readOnly = true, label = { Text("GPS定位") },'
)

# Fix notes fields
content = content.replace(
    'OutlinedTextField(notes, { notes = it }, label = { Text("备注") }, maxLines = 2, Modifier.fillMaxWidth())',
    'OutlinedTextField(value = notes, onValueChange = { notes = it }, label = { Text("备注") }, maxLines = 2, modifier = Modifier.fillMaxWidth())'
)

# Fix 3: Icon null contentDescriptions
content = content.replace(
    'Icon(Icons.Outlined.Delete, null, tint = WarmOrange.copy(alpha = 0.6f), Modifier.size(20.dp))',
    'Icon(Icons.Outlined.Delete, contentDescription = null, tint = WarmOrange.copy(alpha = 0.6f), modifier = Modifier.size(20.dp))'
)

# Fix remaining Icon calls with positional null
old = 'Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) { Icon(Icons.Outlined.Nature, null, Modifier.size(20.dp), tint = ForestGreen) }'
new = 'Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) { Icon(Icons.Outlined.Nature, contentDescription = null, modifier = Modifier.size(20.dp), tint = ForestGreen) }'
content = content.replace(old, new)

old2 = 'Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) { Icon(Icons.Outlined.Folder, null, Modifier.size(24.dp), tint = ForestGreen) }'
new2 = 'Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) { Icon(Icons.Outlined.Folder, contentDescription = null, modifier = Modifier.size(24.dp), tint = ForestGreen) }'
content = content.replace(old2, new2)

with open(path, "w", encoding="utf-8") as f:
    f.write(content)

print("All fixes applied:", len(content), "chars")
