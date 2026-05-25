import re

path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt"

# Read as binary
with open(path, "rb") as f:
    data = bytearray(f.read())

# The corruption pattern: in Chinese strings, the last char + closing " got corrupted
# Pattern to search: EF BF BD 3F (U+FFFD followed by ASCII ?)
# These appear where a valid Chinese UTF-8 sequence should be followed by "

corrupt = bytes([0xEF, 0xBF, 0xBD, 0x3F])
count = 0
pos = 0
positions = []
while True:
    pos = data.find(corrupt, pos)
    if pos == -1:
        break
    positions.append(pos)
    pos += 1

print(f"Found {len(positions)} corruption markers at byte positions:")
for p in positions:
    # Show surrounding context
    start = max(0, p - 10)
    end = min(len(data), p + 10)
    ctx = data[start:end]
    print(f"  {p}: ...{ctx.hex(' ')}... -> ASCII: {ctx.decode('latin-1')}")

# For each corruption, we need to fix it. The pattern is:
# valid Chinese bytes + EF BF BD 3F + (next char, should be ) or , or newline)
# We need to find what character was lost and add closing "

# Strategy: replace EF BF BD 3F with closing " and hope the lost char wasn't critical
# Actually, let's check what comes after the 3F byte
for p in positions:
    after = data[p+4:p+6]
    print(f"  After corruption at {p}: {after.hex(' ')} = {after.decode('latin-1')}")

with open(path, "wb") as f:
    f.write(data)
