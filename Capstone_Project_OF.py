# Orando Francis
# Assignment:Final Project
#Reflection: Share what you liked about the assignment?
#            I liked creating the banking system as it allowed me to practice using the various functions and see how well they all work together
#           Share what you struggled with?
#           It was difficult to ensure users entered a valid number and also keeping track of the account balances and transactions.
#           Explain in your own 100-150 words what you learned this semester and how each of your previous coding assignments helpedto prepare you to code this project?
#           This semester I learned how to use variables, calculations, conditional statements, loops, functions, and lists various coding assignments that i did helped me understand how to
#           organize code and solve problems step by step. I learned how to get input from users, convert data into numbers, and use if statements to make decisions. I also learned how to use
#           loops to repeat instructions and functions to organize code which helped me understand how to handle errors and work with lists all helped prepare me
#           to create this banking project.


accountBalanceOF = 0.0

transactionHistoryOF = []


def PromptForInput(promptMessageOF):

    while True:
        try:
            amountOF = float(input(promptMessageOF))

            if amountOF > 0:
                return amountOF
            else:
                print("Enter a number that is > 0")

        except ValueError:
            print("Enter a valid number.")


def Deposit():

    global accountBalanceOF

    depositAmountOF = PromptForInput("Enter deposit amount: ")

    accountBalanceOF = accountBalanceOF + depositAmountOF

    transactionHistoryOF.append(
        "Deposit".ljust(20) +
        "$" + format(depositAmountOF, ",.2f").rjust(12)
    )

    print("Deposit successful! New balance: $",
          format(accountBalanceOF, ",.2f"))


def Withdraw():

    global accountBalanceOF

    withdrawalAmountOF = PromptForInput("Enter withdrawal amount: ")

    while withdrawalAmountOF > accountBalanceOF:

        print("Insufficient funds. Your balance is $",
              format(accountBalanceOF, ",.2f"))

        withdrawalAmountOF = PromptForInput(
            "Enter withdrawal amount: "
        )

    accountBalanceOF = accountBalanceOF - withdrawalAmountOF

    transactionHistoryOF.append(
        "Withdrawal".ljust(20) +
        "$" + format(withdrawalAmountOF, ",.2f").rjust(12)
    )

    print("Withdrawal successful! New balance: $",
          format(accountBalanceOF, ",.2f"))


def CheckBalance():

    print("-----------------------------------")
    print("         ACCOUNT BALANCE")
    print("-----------------------------------")

    print("Current Balance: $",
          format(accountBalanceOF, ",.2f"))

    print("-----------------------------------")


def TransactionHistory():

    print("------------------------------------------------")
    print("                TRANSACTION HISTORY")
    print("------------------------------------------------")

    if len(transactionHistoryOF) == 0:

        print("No transactions available.")

    else:

        print("Transaction".ljust(25) + "Amount".rjust(15))
        print("------------------------------------------------")

        for transactionOF in transactionHistoryOF:

            print(transactionOF)

    print("------------------------------------------------")
    print("Current Balance: $",
          format(accountBalanceOF, ",.2f"))
    print("------------------------------------------------")


def InterestApplication():

    global accountBalanceOF

    if accountBalanceOF == 0:

        print("Balance is 0. No interest will be calculated.")

    else:

        interestRateOF = PromptForInput(
            "Enter interest rate: "
        )

        interestAmountOF = (
            accountBalanceOF * (interestRateOF / 100 / 12)
        )

        accountBalanceOF = accountBalanceOF + interestAmountOF

        transactionHistoryOF.append(
            "Interest".ljust(20) +
            "$" + format(interestAmountOF, ",.2f").rjust(12)
        )

        print("Interest applied: $",
              format(interestAmountOF, ",.2f"))

        print("New balance: $",
              format(accountBalanceOF, ",.2f"))


def ProduceStatement():

    fileNameOF = "OFBankStatements.txt"

    try:

        statementFileOF = open(fileNameOF, "w")

        statementFileOF.write("----------------------------------------\n")
        statementFileOF.write("          BANK STATEMENT\n")
        statementFileOF.write("----------------------------------------\n")

        statementFileOF.write(
            "Transaction".ljust(25) + "Amount".rjust(15) + "\n"
        )

        statementFileOF.write("----------------------------------------\n")

        if len(transactionHistoryOF) == 0:

            statementFileOF.write("No transactions available.\n")

        else:

            for transactionOF in transactionHistoryOF:

                statementFileOF.write(transactionOF + "\n")

        statementFileOF.write("----------------------------------------\n")

        statementFileOF.write(
            "Final Balance: $" +
            format(accountBalanceOF, ",.2f") + "\n"
        )

        statementFileOF.write("----------------------------------------\n")

        statementFileOF.close()

        print("Bank statement successfully created!")
        print("File name:", fileNameOF)

    except:

        print("Error creating the bank statement.")


def main():

    print("Welcome to Orando Francis's Python Mini Banking System")

    menuOptionOF = 0

    while menuOptionOF != 6:

        print()
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Calculate and Apply Interest")
        print("6. Exit")

        try:

            menuOptionOF = int(input("Choose an option (1-6): "))

            if menuOptionOF == 1:

                Deposit()

            elif menuOptionOF == 2:

                Withdraw()

            elif menuOptionOF == 3:

                CheckBalance()

            elif menuOptionOF == 4:

                TransactionHistory()

            elif menuOptionOF == 5:

                InterestApplication()

            elif menuOptionOF == 6:

                print("Thank you for using the banking system!")

                ProduceStatement()

            else:

                print("Invalid option. Please choose 1-6.")

        except ValueError:

            print("Please enter a valid menu number.")


main()
