path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt"
with open(path, "rb") as f:
    data = f.read()

# Search for 0x3F near Chinese-looking bytes
print(f"File size: {len(data)} bytes")
print(f"Quote count (0x22): {data.count(0x22)}")

# Find ALL positions of 0x3F that follow a byte > 0x7F
positions = []
for i in range(1, len(data)):
    if data[i] == 0x3F and data[i-1] > 0x7F:
        positions.append(i)

print(f"0x3F following non-ASCII: {len(positions)}")
for p in positions[:30]:
    ctx = data[max(0,p-4):min(len(data),p+4)]
    print(f"  byte {p}: {ctx.hex(' ')}")
