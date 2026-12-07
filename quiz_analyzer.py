quiz = []
for i in range(1,6):
  score = int(input(f"Enter Quiz {i} score: "))
  quiz.append(score)

print("\n===== QUIZ SCORE REPORT =====")
print(f"Quiz Scores: {quiz}")
print(f"Number of Quizzes: {len(quiz)}")
print(f"Total Score: {sum(quiz)}")
average = sum(quiz)/len(quiz)
print(f"Average Score: {average:.2f}")
print(f"Highest Score: {max(quiz)}")
print(f"Lowest Score: {min(quiz)}")
print(f"Ascending: {sorted(quiz)} ")
print(f"Descending: {sorted(quiz,reverse=True)}")
print(f"Original Scores: {quiz}")
