score_list = []
score = 0

for i in range (1,6):
    score = int(input(f"Enter Score {i}: "))

    while score < 0 or score > 10 :
        print("Score must be an integer from 0 - 10.")
        score = int(input(f"Enter Score {i}: "))

    score_list.append(score)

backup = score_list.copy()
print(f"Original Scores: {score_list}")
print("Backup successfully created.")

choice = 0

while choice != 12:
    print("\n1. Display Scores — Display the current list.")
    print("2. Add Score — Add a valid score using append().")
    print("3. Insert Score — Insert a valid score at a valid index using insert().")
    print("4. Remove Score — Remove the first occurrence using remove().")
    print("5. Remove Last Score — Remove and display the last score using pop().")
    print("6. Search Score — Search using count() and index().")
    print("7. Generate Statistics — Display count, total, average, highest and lowest scores.")
    print("8. Sort Scores — Ask for ascending or descending order; use sort().")
    print("9. Reverse Scores — Reverse current order using reverse().")
    print("10. Clear Scores — Remove all scores using clear().")
    print("11. Restore Original Scores — Restore original scores using copy().")
    print("12. Exit — Terminate the program.")

    choice = int(input("\nEnter your choice: "))
    if 1 <= choice <= 12:
        if choice == 1:
            print(f"Current Scores: {score_list}")

        elif choice == 2:
            add = int(input("Enter score to add: "))

            while add < 0 or add > 10:
                print("Invalid score! Enter a score from 0 to 10.")
                add = int(input("Enter score to add: "))

            score_list.append(add)
            print(f"Updated Scores: {score_list}")

        elif choice == 3:
            insert = int(input("Enter score to insert: "))
            index = int(input("Enter index of score: "))

            while insert < 0 or insert > 10:
                insert = int(input("Invalid score! Enter a score from 0 to 10."))
            while index > len(score_list):
                index = int(input("Invalid index! Enter another: "))

            score_list.insert(index, insert)
            print(f"Updated Scores: {score_list}")

        elif choice == 4:
            print("First Score Removed")
            score_list.remove(score_list[0])
            print(f"Updated Scores: {score_list}")

        elif choice == 5:
            print(f"Last Score: {score_list.index[-1]}")
            print("Last Score Removed")
            score_list.pop(score_list[-1])
            print(f"Updated Scores: {score_list}")

        elif choice == 6:
            search = int(input("Enter score to search: "))

            while search not in score_list:
                print("Score not found.")
                search = int(input("Enter score to search: "))

            print(f"Number of Occurrences: {score_list.count(search)}")
            print(f"First Index: {score_list.index(search)}")

        elif choice == 7:
            print("===== SCORE STATISTICS =====")
            print(f"Scores: {score_list}")
            print(f"Number of Scores: {len(score_list)}")
            print(f"Total Score: {sum(score_list)}")

            average = sum(score_list)/len(score_list)

            print(f"Average Score: {average:.2f}")
            print(f"Highest Score: {max(score_list)}")
            print(f"Lowest Score: {min(score_list)}")

        elif choice == 8:
            print("[A] Ascending")
            print("[D] Descending")
            order = input("Enter sorting order: ")
            score_list.sort()
            if order == "A":
                print(f"Sorted Scores: {score_list}")
            elif order == "D":
                print(f"Sorted Scores: {sorted(score_list, reverse=True)}")

        elif choice == 9:
            score_list.reverse()
            print(f"Reversed Scores: {score_list}")

        elif choice == 10:
            score_list.clear()
            print("All scores have been cleared.")
            print(f"Current Scores: {score_list}")

        elif choice == 11:
            print("Original scores successfully restored.")
            print(f"Current Scores: {backup}")

        elif choice == 12:
            print("Thank you for using the system!")