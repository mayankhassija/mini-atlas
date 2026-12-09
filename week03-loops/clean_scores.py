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

def summarize_scores(scores):
    valid_count = valid_total = 0
    for score in scores:
        if is_valid_score(score):
            valid_count = valid_count + 1
            valid_total = valid_total + score

    invalid_score = len(scores) - valid_count
    
    if valid_count > 0:
        average = valid_total / valid_count
    elif valid_count == 0:
        average = None
    
    return (f"scores = {scores} , valid_total = {valid_total}, valid_count = {valid_count}, average = {average}, invalid_score = {invalid_score}\n")

print(summarize_scores([1,2,3]))
print(summarize_scores([72, -5, 88, 105, 90]))
print(summarize_scores([]))
# @mayankhassija ➜ /workspaces/mini-atlas (main) $ /home/codespace/.python/current/bin/python3 /workspaces/mini-atlas/week03-loops/clean_scores.py
# total = 90, average = 90.0
# scores = [1, 2, 3] , valid_total = 6, valid_count = 3, average = 2.0, invalid_score = 0

# scores = [72, -5, 88, 105, 90] , valid_total = 250, valid_count = 3, average = 83.33333333333333, invalid_score = 2

# scores = [] , valid_total = 0, valid_count = 0, average = None, invalid_score = 0

# @mayankhassija ➜ /workspaces/mini-atlas (main) $ 