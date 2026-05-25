# Check if other files are intact
import os

ui_dir = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui"
for f in os.listdir(ui_dir):
    if f.endswith(".kt") and f != "ForestrySurveyApp.kt":
        path = os.path.join(ui_dir, f)
        with open(path, "rb") as fh:
            data = fh.read()
        try:
            text = data.decode("utf-8")
            chars = len(text)
            print(f"{f}: {chars} chars, UTF-8 OK")
        except:
            print(f"{f}: UTF-8 DECODE ERROR!")
