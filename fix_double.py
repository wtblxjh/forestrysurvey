path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt"

# Read raw bytes
with open(path, "rb") as f:
    data = f.read()

# The file is double-UTF8 encoded. Original UTF-8 bytes were:
# 1. Corrupted (last byte of Chinese chars -> 0x3F)
# 2. Then re-encoded as UTF-8 again (each byte treated as Latin-1 char)

# Step 1: Decode as UTF-8 and re-encode as Latin-1 to reverse double-encoding
# But this loses info because the corruption already happened

# Let me try: read as UTF-8, this gives us the already-corrupted Latin-1 interpretation
# Then encode as Latin-1 to get back to the single-corrupted state

try:
    text = data.decode("utf-8")
    # This text has the corrupted Chinese chars as individual Latin-1 chars
    # Now encode each char as Latin-1 to get back original bytes
    raw = text.encode("latin-1")
    print(f"Decoded {len(data)} -> {len(text)} chars -> {len(raw)} raw bytes")
    
    # Now fix: find 0x3F in raw where it should be a Chinese char byte + missing 0x22
    raw = bytearray(raw)
    
    # Find patterns: Ex xx 3F where it should be Ex xx yy 22
    fixes_made = 0
    i = 0
    while i < len(raw) - 2:
        if 0xE0 <= raw[i] <= 0xEF and 0x80 <= raw[i+1] <= 0xBF and raw[i+2] == 0x3F:
            # This is a corrupted Chinese char. The 3F should be the correct third byte.
            # We don't know the correct third byte.
            # BUT: after 3F, there should be a 0x22 (closing quote). Let's check.
            # If next byte after 3F is not 0x22, we need to insert one.
            # Replace 3F with a placeholder and add 0x22
            raw[i+2] = 0x22  # Replace 3F with closing quote
            # The Chinese char is now incomplete (lost last byte), but the string is closed
            fixes_made += 1
        i += 1
    
    print(f"Fixed {fixes_made} strings")
    
    # Write back as proper UTF-8
    with open(path, "wb") as f:
        f.write(raw)
    
    # Verify
    with open(path, "r", encoding="utf-8") as f:
        result = f.read()
    print(f"Final quotes: {result.count(chr(34))} (even: {result.count(chr(34)) % 2 == 0})")
    
except Exception as e:
    print(f"Error: {e}")
