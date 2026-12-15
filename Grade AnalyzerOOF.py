#   Name:Orando Francis
#   Assignment:Grade Analyzer
#   Reflections: Share What you Liked about this assignment?
#   I liked learning how to calculate average and letter grades using Python
#   Share what you struggled with?
#   I struggled with the logic for dropping the lowest test score
#   Share how you figured out the drop the lowest grade and how many if statements
#   I had to use the min () function to find the lowest score and substract it from the total before calculating the average.
#   Share three things you learned on this assignment:
#   1. I learned how to use the if/elif and else statements
#   2. I learned how to calculate averages
#   3. I learned how to calculate the letter grades
#
#

NameOOF = input("Enter your  name: ")
Test1OOF = int(input("Enter Test 1 score: "))
Test2OOF = int(input("Enter Test 2 score: "))
Test3OOF = int(input("Enter Test 3 score: "))
Test4OOF = int(input("Enter Test 4 score: "))
if (Test1OOF < 0 or Test2OOF < 0 or
    Test3OOF < 0 or Test4OOF < 0):
    print("Error: Test scores must be greater than 0.")
    raise SystemExit
DropLowestOOF = input(
    "Do you want to drop the lowest test score? (Y/N): "
).strip().upper()
if DropLowestOOF != "Y" and DropLowestOOF != "N":
    print("Error: Please enter Y or N.")
    raise SystemExit
if DropLowestOOF == "Y":
    AverageOOF = (
        Test1OOF + Test2OOF + Test3OOF + Test4OOF
        - min(Test1OOF, Test2OOF, Test3OOF, Test4OOF)
    ) / 3
else:
    AverageOOF = (
        Test1OOF + Test2OOF + Test3OOF + Test4OOF
    ) / 4
if AverageOOF >= 97:
    LetterGradeOOF = "A+"
elif AverageOOF >= 93:
    LetterGradeOOF = "A"
elif AverageOOF >= 90:
    LetterGradeOOF = "A-"
elif AverageOOF >= 87:
    LetterGradeOOF = "B+"
elif AverageOOF >= 83:
    LetterGradeOOF = "B"
elif AverageOOF >= 80:
    LetterGradeOOF = "B-"
elif AverageOOF >= 77:
    LetterGradeOOF = "C+"
elif AverageOOF >= 73:
    LetterGradeOOF = "C"
elif AverageOOF >= 70:
    LetterGradeOOF = "C-"
elif AverageOOF >= 67:
    LetterGradeOOF = "D+"
elif AverageOOF >= 63:
    LetterGradeOOF = "D"
elif AverageOOF >= 60:
    LetterGradeOOF = "D-"
else:
    LetterGradeOOF = "F"
print("\nGrade Analyzer Results")
print("----------------------")
print("Student Name:", NameOOF)
print("Average:", format(AverageOOF, ".1f"))
print("Letter Grade:", LetterGradeOOF)   
