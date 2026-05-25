import re
path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\data\repository\SurveyRepository.kt"
with open(path, "r", encoding="utf-8") as f:
    c = f.read()
c = re.sub(r"u'([^']*)'", r'"\1"', c)
with open(path, "w", encoding="utf-8") as f:
    f.write(c)
print("Fixed SurveyRepository.kt")
