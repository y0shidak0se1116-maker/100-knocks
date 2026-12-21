!pip install google-genai

import csv
from google import genai
from google.colab import userdata
import time

api_key = userdata.get('GEMINI_API_KEY')
client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.5-flash-lite"

prompt = []
answers = []
result = []
with open("miscellaneous.csv", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    for row in reader:
      if row[-1] == "A":
        question = row[0] + " A: " + row[4] + " B: " + row[2] + " C: " + row[3] + " D: " + row[1] + "解答はA、B、C、Dの記号だけで答えてください"
      elif row[-1] == "B":
        question = row[0] + " A: " + row[1] + " B: " + row[4] + " C: " + row[3] + " D: " + row[2] + "解答はA、B、C、Dの記号だけで答えてください"
      elif row[-1] == "C":
        question = row[0] + " A: " + row[1] + " B: " + row[2] + " C: " + row[4] + " D: " + row[3] + "解答はA、B、C、Dの記号だけで答えてください"
      elif row[-1] == "D":
        question = row[0] + " A: " + row[1] + " B: " + row[2] + " C: " + row[3] + " D: " + row[4] + "解答はA、B、C、Dの記号だけで答えてください"
      prompt.append(question)
      answers.append("D")
      response = client.models.generate_content(model = MODEL_NAME,
            contents = question)
      result.append(response.text)
      time.sleep(4)

count = 0
for pred, ans in zip(result, answers):
  if pred.strip() == ans:
    count += 1

accuracy = count / len(result)
print(f"正答率 : {accuracy}")
