# Suppose you loop through scores = [72, 88, 95, 64, 90] and want to count how many scores are >= 80. What happens if you forget to initialize count = 0 before the for loop?
# for i in [72, 88, 95, 64, 90]:
#     if i >= 80:
#         count = count + 1
# print(count)

# @mayankhassija ➜ /workspaces/mini-atlas (main) $ /home/codespace/.python/current/bin/python3 /workspaces/mini-atlas/week03-loops/loops.py
# Traceback (most recent call last):
#   File "/workspaces/mini-atlas/week03-loops/loops.py", line 4, in <module>
#     count = count + 1
#             ^^^^^
# NameError: name 'count' is not defined. Did you mean: 'round'?
# @mayankhassija ➜ /workspaces/mini-atlas (main) $ 

scores = [72, 88, 95, 64, 90]
# scores = []
# mayankhassija ➜ /workspaces/mini-atlas (main) $ /home/codespace/.python/current/bin/python3 /workspaces/mini-atlas/week03-loops/score_summary.py
# Empty
# @mayankhassija ➜ /workspaces/mini-atlas (main) $ 

# a function letter_grade(score) that returns "A" (>= 90), "B" (>= 80), "C" (>= 70), "D" (>= 60), or "F" (< 60), and test it on a few sample scores with print(...).

def letter_grade(score):
    if score < 0 or score > 100:
        return "Invalid"
    elif score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    elif score < 60:
        return "F"

if len(scores) == 0:
    print("Empty")

else:
    # Uses a for loop to compute both the total of all scores and the count of scores >= 80.
    total = count = 0

    for i in scores:
        total = total + i
        if i >= 80:
            count = count + 1
        print(letter_grade(i))

    # Prints the total, the average (total / len(scores)), and how many scores are >= 80.
    average = total / len(scores)
    print(f"total = {total} average = {average} count = {count}")

    # summary status
    if average >= 85:
        print("Strong Class")
    elif average >= 60:
        print("Passing")
    else:
        print("Needs review")

# @mayankhassija ➜ /workspaces/mini-atlas (main) $ /home/codespace/.python/current/bin/python3 /workspaces/mini-atlas/week03-loops/score_summary.py
# total = 409 average = 81.8 count = 3
# Passing

