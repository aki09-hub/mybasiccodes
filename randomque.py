import json
import random
from html import unescape
from urllib.request import urlopen

url = "https://opentdb.com/api.php?amount=1&type=multiple"

with urlopen(url, timeout=10) as response:
    data = json.loads(response.read().decode("utf-8"))

if data["response_code"] != 0:
    raise SystemExit("Could not fetch a question. Try again.")

question = data["results"][0]
print(unescape(question["question"]))

answers = question["incorrect_answers"] + [question["correct_answer"]]
random.shuffle(answers)

letters = "abcd"
for letter, answer in zip(letters, answers):
    print(f"{letter}. {unescape(answer)}")

while True:
    choice = input("Your answer (a/b/c/d): ").lower().strip()
    if choice in letters:
        break
    print("Please enter a, b, c, or d.")

if answers[letters.index(choice)] == question["correct_answer"]:
    print("Correct!")
else:
    print("Incorrect.")