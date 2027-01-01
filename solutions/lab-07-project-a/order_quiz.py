"""Project A: the Copperleaf order quiz."""

QUESTIONS = [
    ("How many rolls are in 3 trays of 6?", "18"),
    ("A loaf costs 7 and you buy 2. What is the total?", "14"),
    ("What is the opposite of open?", "closed"),
    ("The bakery opens at 7. How many hours until 9?", "2"),
    ("Which item is a long French loaf?", "baguette"),
]

print("Copperleaf order quiz")
score = 0
for number, (question, answer) in enumerate(QUESTIONS, start=1):
    print(f"Question {number} of {len(QUESTIONS)}: {question}")
    reply = input().strip().lower()
    if reply == answer:
        print("Correct!")
        score = score + 1
    else:
        print(f"Not quite. The answer is {answer}.")

print(f"Score: {score} of {len(QUESTIONS)}")
if score == len(QUESTIONS):
    print("Perfect shift!")
elif score >= 3:
    print("Good work.")
else:
    print("Keep practising.")
