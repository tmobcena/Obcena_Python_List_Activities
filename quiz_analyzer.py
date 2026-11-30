quiz_scores = []
quiz = 0

for i in range (1,6):
    quiz = int(input(f"Enter Quiz {i} score: "))
    quiz_scores.append(quiz)

average = sum(quiz_scores) / len(quiz_scores)

print("===== QUIZ SCORE REPORT =====")
print(f"Quiz Scores: {quiz_scores}")
print(f"Number of Quizzes: {len(quiz_scores)}")
print(f"Total Score: {sum(quiz_scores)}")
print(f"Average Score: {average:.2f}")
print(f"Highest Score: {max(quiz_scores)}")
print(f"Lowest Score: {min(quiz_scores)}")

original = quiz_scores.copy()
quiz_scores.sort()
print(f"Ascending: {quiz_scores}")
print(f"Descending: {sorted(quiz_scores, reverse=True)}")
print(f"Original Scores: {original}")