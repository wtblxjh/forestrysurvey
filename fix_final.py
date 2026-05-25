path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt"

# Read as Latin-1 (preserves all bytes as-is, no UTF-8 decoding)
with open(path, "r", encoding="latin-1") as f:
    text = f.read()

# Now text contains each byte as a single Latin-1 char
# Each Chinese UTF-8 byte (like 0xE6) is a single Latin-1 char
# But the corruption turned some bytes to 0x3F

# Fix: for corrupted Chinese chars where last byte is ?, replace ? with correct byte + "
# We need to encode back to bytes for the fix

raw = text.encode("latin-1")  # This gives us the original bytes
raw = bytearray(raw)

# Find all patterns: valid 3-byte UTF-8 start + cont + 0x3F (should be cont + 0x22)
# But we need to know what the correct third byte is!

# Strategy: look for Ex xx 3F pattern and replace with Ex xx yy 22
# We can compute yy from the Unicode codepoint derived from Ex and xx bytes (partially)
# But 3-byte UTF-8: 1110xxxx 10xxxxxx 10yyyyyy
# From first two bytes we can recover: xxxx xxxxxx = top 10 bits
# The bottom 6 bits (yyyyyy) are in the third byte

# Given we only know top 10 bits, there are 64 possible characters.
# We need to pick the right one from context.

# SIMPLEST FIX: just remove the broken char (2 bytes) and add closing "
# This loses one Chinese character per broken string but keeps the rest intact

i = 0
while i < len(raw) - 2:
    if (0xE0 <= raw[i] <= 0xEF and 0x80 <= raw[i+1] <= 0xBF and raw[i+2] == 0x3F):
        # Found corrupted char at position i
        # Replace the two bytes (i, i+1) with nothing, change 0x3F to 0x22
        # This removes the broken character
        del raw[i:i+2]  # Remove the two valid bytes
        raw[i] = 0x22   # Change 0x3F to 0x22
    i += 1

# Write back
with open(path, "wb") as f:
    f.write(raw)

# Verify UTF-8 validity
try:
    with open(path, "r", encoding="utf-8") as f:
        result = f.read()
    quotes = result.count('"')
    ok = quotes % 2 == 0
    print(f"OK: quotes={quotes}, even={ok}, chars={len(result)}")
except UnicodeDecodeError as e:
    print(f"FAIL: UTF-8 error at byte {e.start}: {e.reason}")
