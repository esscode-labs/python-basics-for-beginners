"""Project A: the Copperleaf order quiz.

Build it in steps (see the lesson): one question, then a loop over all questions, then the score, then the rating.
Print exactly:

Copperleaf order quiz
Question 1 of 5: <question>
Correct!            (or: Not quite. The answer is <answer>.)
...
Score: 3 of 5
Good work.          (5 right: Perfect shift!  3 or 4: Good work.  fewer: Keep practising.)

An answer counts when it equals the expected text after .strip().lower(). A blank reply is simply wrong.
"""

QUESTIONS = [
    ("How many rolls are in 3 trays of 6?", "18"),
    ("A loaf costs 7 and you buy 2. What is the total?", "14"),
    ("What is the opposite of open?", "closed"),
    ("The bakery opens at 7. How many hours until 9?", "2"),
    ("Which item is a long French loaf?", "baguette"),
]

# TODO: write the quiz
