def is_valid_score(score):
    if 0 <= score <= 100 :
        return True
    else:
        return False

scores = [-5, 105, 90]

count = total = 0


for i in scores:
    if is_valid_score(i):
        count = count + 1
        total = total + i
if count != 0:
    print(f"total = {total}, average = {total / count:.1f}")
else:
    print(0)

# @mayankhassija ➜ /workspaces/mini-atlas (main) $ /home/codespace/.python/current/bin/python3 /workspaces/mini-atlas/week03-loops/clean_scores.py
# total = 90, average = 90.0