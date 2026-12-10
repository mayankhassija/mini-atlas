# Write : In a new file (week03-loops/three_score_grade.py), write a function that checks whether s1, s2, and s3 are each valid (0 <= score <= 100, reusing is_valid_score if you import or define it there). If any score is out of range, return "Invalid input". Otherwise compute average = (s1 + s2 + s3) / 3 and return (average, letter_grade(average)).
from clean_scores import is_valid_score, letter_grade
def three_score_report(s1 = None, s2 = None, s3 = None):
    if s1 is None or s2 is None or s3 is None:
        return "Invalid input"
    total = 0
    for i in [s1, s2, s3]:
        if is_valid_score(i):
            total = total + i
        else:
            return "Invalid input" 
    average = total / len((s1,s2,s3))
    return average, letter_grade(average)

def average_and_grade(scores):
    total = 0
    average = 0
    for i in scores:
        if is_valid_score(i):
            total = total + i
        else:
            return "Invalid input" 
    
    if len(scores) != 0:
        average = total / len(scores)
        return average, letter_grade(average)
        
    else:
        return "Invalid input"

if __name__ == "__main__":
    print("three_score_report:")
    print(three_score_report(1, 3, 5), "\n")
    print(three_score_report(1, 3, -5), "\n")
    print(f"(100, 100, 100) \n",three_score_report(100, 100, 100))
    print(f"() \n",three_score_report())

    print("###########")

    print("average_and_grade:")
    print(f"(1, 3, 2, 5) \n", average_and_grade((1, 3, 2, 5)), "\n")
    print(f"(1, 3, -5) \n", average_and_grade((1, 3, -5)), "\n")
    print(f"([]) \n",average_and_grade([]), "\n")
    print(f"(90, 85, 80) \n",average_and_grade((90, 85, 80)))


# @mayankhassija ➜ /workspaces/mini-atlas (main) $ /home/codespace/.python/current/bin/python3 /workspaces/mini-atlas/week03-loops/three_score_grade.py
# three_score_report:
# (3.0, 'F') 

# Invalid input 

# (100, 100, 100) 
#  (100.0, 'A')
# () 
#  Invalid input
# ###########
# average_and_grade:
# (1, 3, 2, 5) 
#  (2.75, 'F') 

# (1, 3, -5) 
#  Invalid input 

# ([]) 
#  Invalid input 

# (90, 85, 80) 
#  (85.0, 'B')
# @mayankhassija ➜ /workspaces/mini-atlas (main) $ 