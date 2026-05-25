path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt"
with open(path, "rb") as f:
    data = f.read()

# Check around byte 11710
p = 11710
start = max(0, p - 30)
end = min(len(data), p + 30)
chunk = data[start:end]
print(f"Bytes around position {p}:")
print(f"  HEX: {chunk.hex(' ')}")
print(f"  Latin-1: {chunk.decode('latin-1', errors='replace')}")

# Also check known-broken line: "locText = "无定位权限"
# Search for "locText" in the binary
loctext = b"locText"
pos = data.find(loctext)
if pos >= 0:
    chunk = data[pos:pos+60]
    print(f"\nBytes around 'locText' at {pos}:")
    print(f"  HEX: {chunk.hex(' ')}")
    
# Check quote bytes
quote_positions = [i for i, b in enumerate(data) if b == 0x22]
print(f"\nTotal quote bytes (0x22): {len(quote_positions)}")

# Try to decode as UTF-8, reporting errors
try:
    text = data.decode('utf-8')
    print("UTF-8 decode: OK")
except UnicodeDecodeError as e:
    print(f"UTF-8 decode error at byte {e.start}: {e.reason}")
    # Show context
    p = e.start
    chunk = data[max(0,p-20):min(len(data),p+20)]
    print(f"  HEX: {chunk.hex(' ')}")
