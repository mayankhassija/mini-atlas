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

# Uses a for loop to compute both the total of all scores and the count of scores >= 80.
total = count = 0
for i in scores:
    total = total + i
    if i >= 80:
        count = count + 1
# Prints the total, the average (total / len(scores)), and how many scores are >= 80.
print(f"total = {total} average = {total / len (scores)} count = {count}")

# @mayankhassija ➜ /workspaces/mini-atlas (main) $ /home/codespace/.python/current/bin/python3 /workspaces/mini-atlas/week03-loops/score_summary.py
# total = 409 average = 81.8 count = 3
