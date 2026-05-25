path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt"
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

# Fix: change onValueChange = {} to properly typed lambda
# The GPS field needs onValueChange: (String) -> Unit
old_gps = 'OutlinedTextField(value = locText, onValueChange = {}, readOnly = true, label = { Text("GPS定位") },'
new_gps = 'OutlinedTextField(value = locText, onValueChange = {}, readOnly = true, label = { Text("GPS定位") },'
# Actually the issue is {} can't be coerced. Let me just remove the comma after label
# and make sure the trailing content is properly structured

# The real fix: () -> Unit {} won't match (String) -> Unit. Use explicit lambda
content = content.replace(
    'onValueChange = {}, readOnly = true, label = { Text("GPS定位") },',
    'onValueChange = {_: String ->}, readOnly = true, label = { Text("GPS定位") },'
)

with open(path, "w", encoding="utf-8") as f:
    f.write(content)
print("GPS fix applied:", len(content), "chars")
