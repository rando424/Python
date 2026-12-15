#Name:Orando Francis
#Assignment:Grade Analyzer
#Reflections: Share What you Liked about this assignment?
#I liked learning how to calculate average and letter grades using Python
#Share what you struggled with?
#I struggled with determining which score was the lowest without using Python's min() function or lists
#Share how you figured out the drop the lowest grade and how many if statements
# I figured out how to drop the lowest grade by comparing the four scores individually using if/elif statements
#Share three things you learned on this assignment:
#   1. I learned how to use the if/elif and else statements
#   2. I learned how to calculate averages
#   3. I learned how to calculate the letter grades

strNameOOF = input("Enter the student's name: ")
try:
    intTest1OOF = int(input("Enter test score 1: "))

    if intTest1OOF < 0:
        print("Negative scores are not allowed.")
        raise SystemExit

    intTest2OOF = int(input("Enter test score 2: "))

    if intTest2OOF < 0:
        print("Negative scores are not allowed.")
        raise SystemExit

    intTest3OOF = int(input("Enter test score 3: "))

    if intTest3OOF < 0:
        print("Negative scores are not allowed.")
        raise SystemExit

    intTest4OOF = int(input("Enter test score 4: "))

    if intTest4OOF < 0:
        print("Negative scores are not allowed.")
        raise SystemExit

except ValueError:
    print("Invalid entry. Please enter whole numbers only.")
    raise SystemExit

strDropLowestOOF = input(
    "Would you like to drop the lowest grade? (Y/N): "
).upper()

if strDropLowestOOF != "Y" and strDropLowestOOF != "N":
    print("Invalid choice. Please enter Y or N.")
    raise SystemExit
intLowestOOF = intTest1OOF

if intTest2OOF < intLowestOOF:
    intLowestOOF = intTest2OOF

if intTest3OOF < intLowestOOF:
    intLowestOOF = intTest3OOF

if intTest4OOF < intLowestOOF:
    intLowestOOF = intTest4OOF
intTotalOOF = (
    intTest1OOF + intTest2OOF + intTest3OOF + intTest4OOF
)

if strDropLowestOOF == "Y":

    # Drop the lowest score and divide by 3.

    intTotalOOF = intTotalOOF - intLowestOOF
    intNumberOfTestsOOF = 3

else:    
    intNumberOfTestsOOF = 4

fltAverageOOF = intTotalOOF / intNumberOfTestsOOF
if fltAverageOOF >= 97:
    strLetterGradeOOF = "A+"

elif fltAverageOOF >= 94:
    strLetterGradeOOF = "A"

elif fltAverageOOF >= 90:
    strLetterGradeOOF = "A-"

elif fltAverageOOF >= 87:
    strLetterGradeOOF = "B+"

elif fltAverageOOF >= 84:
    strLetterGradeOOF = "B"

elif fltAverageOOF >= 80:
    strLetterGradeOOF = "B-"

elif fltAverageOOF >= 77:
    strLetterGradeOOF = "C+"

elif fltAverageOOF >= 74:
    strLetterGradeOOF = "C"

elif fltAverageOOF >= 70:
    strLetterGradeOOF = "C-"

elif fltAverageOOF >= 67:
    strLetterGradeOOF = "D+"

elif fltAverageOOF >= 64:
    strLetterGradeOOF = "D"

elif fltAverageOOF >= 60:
    strLetterGradeOOF = "D-"

else:
    strLetterGradeOOF = "F"
print("\n========== GRADE ANALYZER ==========")

print("Student Name:", strNameOOF)

print("Test Score 1:", intTest1OOF)
print("Test Score 2:", intTest2OOF)
print("Test Score 3:", intTest3OOF)
print("Test Score 4:", intTest4OOF)

print("Drop Lowest Grade:", strDropLowestOOF)

if strDropLowestOOF == "Y":
    print("Lowest Grade Dropped:", intLowestOOF)

print("------------------------------------")

print("Final Average: {:.1f}".format(fltAverageOOF))

print("Letter Grade:", strLetterGradeOOF)

print("====================================")


