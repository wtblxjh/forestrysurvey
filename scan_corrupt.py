# Step 1: Read the corrupted file as binary
path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt"
with open(path, "rb") as f:
    data = bytearray(f.read())

# Step 2: Find ALL positions where we have partial UTF-8 followed by 0x3F
# A valid UTF-8 multi-byte sequence starts with specific byte patterns:
# 2-byte: 110xxxxx 10xxxxxx
# 3-byte: 1110xxxx 10xxxxxx 10xxxxxx
# The corruption: last byte of a multi-byte char replaced by 0x3F

# Let me scan for the pattern: inside a string literal (after "), find Chinese bytes followed by 0x3F
# Then check what should follow

import re

# Find all corruption points
corruptions = []
i = 0
in_string = False
string_start = -1

while i < len(data):
    b = data[i]
    if b == 0x22:  # double quote
        if not in_string:
            in_string = True
            string_start = i
        else:
            in_string = False
    
    # Check for partial UTF-8: a byte >= 0xE0 (start of 3-byte) followed by valid continuation, then 0x3F
    if b >= 0xE0 and b < 0xF0 and i+2 < len(data):
        b1 = data[i+1]
        b2 = data[i+2]
        # Valid first continuation byte: 0x80-0xBF
        if 0x80 <= b1 <= 0xBF and b2 == 0x3F:
            # This might be corruption: 3-byte start + valid cont + 0x3F
            corruptions.append(i)
    elif b >= 0xC0 and b < 0xE0 and i+1 < len(data):
        b1 = data[i+1]
        if b1 == 0x3F:
            corruptions.append(i)
    i += 1

print(f"Found {len(corruptions)} potential corruptions:")
for pos in corruptions[:20]:
    ctx = data[max(0,pos-2):min(len(data),pos+5)]
    print(f"  byte {pos}: {ctx.hex(' ')}")
