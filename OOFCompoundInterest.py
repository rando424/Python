#Name:Orando Francis
#Assignment:Compound Interest Loop
#
#Reflections:What i liked about the assignment:
#           I liked learning how to canculate compound interest with Python
#Share what you struggled with:
# I struggled with calculating how many months it would take to reach the savings goal.
#Explain the common and diffference of python while and for loops.
#A for loop repeats a known number of times while a while loop repeats as long as a condition is met.
#
#Which type of loops did you use for this assignment did you use and why?
#I used while loops for input validation and for reachine the savings goals as the number of repetition was unknown, i also used for loop to calculate monthly compound interest because the number of month was already known
#
#How many loops are present in your code.
#there are currently 3 loop statements in my code
#
#Share 3 things you learned on this assignemnt
#   1.i learned how to use while loop and for loops in my code
#   2.  I learned how to calculate monthly compound interest
#   3.  I learned how to validate user input in my code while using the various loops
def get_numberOOF(strPromptOOF, strTypeOOF, bAllowZeroOOF=False):

    while True:
        try:
            if strTypeOOF == "int":
                iValueOOF = int(input(strPromptOOF))
            else:
                fValueOOF = float(input(strPromptOOF))
                iValueOOF = fValueOOF

            if bAllowZeroOOF:
                if iValueOOF >= 0:
                    return iValueOOF
            else:
                if iValueOOF > 0:
                    return iValueOOF

            print("Error: Please enter a valid positive number.")

        except ValueError:
            print("Error: Please enter a numeric value.")
fDepositOOF = get_numberOOF(
    "Enter your initial deposit: $", "float"
)

fInterestRateOOF = get_numberOOF(
    "Enter annual interest rate (%): ", "float"
)

iMonthsOOF = get_numberOOF(
    "Enter number of months: ", "int"
)

fGoalOOF = get_numberOOF(
    "Enter your savings goal: $", "float", True
)
fAnnualRateOOF = fInterestRateOOF / 100

fMonthlyRateOOF = fAnnualRateOOF / 12
fAccountBalanceOOF = fDepositOOF

print("\nMONTHLY COMPOUND INTEREST")
print("------------------------------")

for iMonthOOF in range(1, iMonthsOOF + 1):

    fMonthlyInterestOOF = (
        fAccountBalanceOOF * fMonthlyRateOOF
    )

    fAccountBalanceOOF = (
        fAccountBalanceOOF + fMonthlyInterestOOF
    )

    print(
        f"Month {iMonthOOF}: "
        f"${fAccountBalanceOOF:,.2f}"
    )
print("\nFINAL ACCOUNT BALANCE")
print("------------------------------")

print(f"Initial Deposit: ${fDepositOOF:,.2f}")
print(f"Annual Interest Rate: {fInterestRateOOF:.2f}%")
print(f"Monthly Interest Rate: {fMonthlyRateOOF:.6f}")
print(f"Number of Months: {iMonthsOOF}")
print(f"Final Balance: ${fAccountBalanceOOF:,.2f}")

fCompoundedSavingsOOF = fDepositOOF
iMonthsToGoalOOF = 0

while fCompoundedSavingsOOF < fGoalOOF:

    fMonthlyInterestOOF = (
        fCompoundedSavingsOOF * fMonthlyRateOOF
    )

    fCompoundedSavingsOOF = (
        fCompoundedSavingsOOF + fMonthlyInterestOOF
    )

    iMonthsToGoalOOF += 1
print("\nSAVINGS GOAL RESULTS")
print("------------------------------")

print(f"Savings Goal: ${fGoalOOF:,.2f}")

if iMonthsToGoalOOF == 0:
    print("You have already reached your savings goal!")
else:
    print(f"Months to reach goal: {iMonthsToGoalOOF}")

    print(
        f"Compounded Savings: "
        f"${fCompoundedSavingsOOF:,.2f}"
    )

print("\nProgram completed successfully!")

    
