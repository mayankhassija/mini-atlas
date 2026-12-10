def is_valid_score(score):
    if 0 <= score <= 100 :
        return True
    else:
        return False

if __name__ == "__main__":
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

if __name__ == "__main__":
    print(summarize_scores([1,2,3]))
    print(summarize_scores([72, -5, 88, 105, 90]))
    print(summarize_scores([]))
# @mayankhassija ➜ /workspaces/mini-atlas (main) $ /home/codespace/.python/current/bin/python3 /workspaces/mini-atlas/week03-loops/clean_scores.py
# total = 90, average = 90.0
# scores = [1, 2, 3] , valid_total = 6, valid_count = 3, average = 2.0, invalid_score = 0

# scores = [72, -5, 88, 105, 90] , valid_total = 250, valid_count = 3, average = 83.33333333333333, invalid_score = 2

# scores = [] , valid_total = 0, valid_count = 0, average = None, invalid_score = 0

# @mayankhassija ➜ /workspaces/mini-atlas (main) $ 

# Write a small function filter_valid_scores(scores) in week03-loops that builds and returns a new list of valid scores using a for loop and is_valid_score(score), then test it on [72, -5, 88, 105, 90] and [] and print the returned lists.

def filter_valid_scores(scores):
    valid_scores = []
    for score in scores:
        if is_valid_score(score):
            valid_scores.append(score)
    return valid_scores

if __name__ == "__main__":
    print(filter_valid_scores([72, -5, 88, 105, 90]), filter_valid_scores([]))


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

if __name__ == "__main__":
    print(letter_grade(85))

def summarize_valid_scores(raw_scores):
    clean = filter_valid_scores(raw_scores)
    summary = summarize_scores(clean)
    grades = []
    for score in clean:
        grades.append(letter_grade(score))
    return grades, summary

if __name__ == "__main__":
    raw_scores = [72, -5, 88, 105, 90, 65]
    grades, summary = summarize_valid_scores(raw_scores)
    print(grades, summary)

# /home/codespace/.python/current/bin/python3 /workspaces/mini-atlas/week03-loops/clean_scores.py
# @mayankhassija ➜ /workspaces/mini-atlas (main) $ /home/codespace/.python/current/bin/python3 /workspaces/mini-atlas/week03-loops/clean_scores.py
# total = 90, average = 90.0
# scores = [1, 2, 3] , valid_total = 6, valid_count = 3, average = 2.0, invalid_score = 0

# scores = [72, -5, 88, 105, 90] , valid_total = 250, valid_count = 3, average = 83.33333333333333, invalid_score = 2

# scores = [] , valid_total = 0, valid_count = 0, average = None, invalid_score = 0

# [72, 88, 90] []
# B
# ['C', 'B', 'A', 'D'] scores = [72, 88, 90, 65] , valid_total = 315, valid_count = 4, average = 78.75, invalid_score = 0

# @mayankhassija ➜ /workspaces/mini-atlas (main) $ 

if __name__ == "__main__":
    clean = filter_valid_scores([-5, 105])
    print(clean)
    # []
    print(summarize_scores(clean))
# scores = [] , valid_total = 0, valid_count = 0, average = None, invalid_score = 0