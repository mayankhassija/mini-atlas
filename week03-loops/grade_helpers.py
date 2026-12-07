
# a function letter_grade(score) that returns "A" (>= 90), "B" (>= 80), "C" (>= 70), "D" (>= 60), or "F" (< 60), and test it on a few sample scores with print(...).

def letter_grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    if score < 60:
        return "F"

print(letter_grade(85))