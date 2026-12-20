
# Name:Orando Francis
# Assignment: Real Estate with Lists
# 
# Reflection:Share What you liked about the assignment?
#    I liked learning how to use lists to store property sales values
#   and how to sort and calculate information from the list as well.
#
#Share What you Struggled With?
#   I struggled with calculating the median, especially when there
#    was an even number of entries.
#
#What is a list and how does it work?
#   A list is a collection of values stored under one variable name.
#   It allows a programmer to store, access, sort, and process data.
#
#Give an example of how a list could be used in one of your previous projects?
# One example of using a list in a previous project would be
# storing student grades and calculating their average.

def getFloatInput(strPromptOF):

    while True:
        try:
            fltValueOF = float(input(strPromptOF))

            if fltValueOF <= 0:
                print("Error: Please enter a positive value greater than zero.")
            else:
                return fltValueOF

        except ValueError:
            print("Error: Please enter a valid numeric value.")


def getMedian(lstValuesOF):

    intCountOF = len(lstValuesOF)
    intMiddleOF = intCountOF // 2

    if intCountOF % 2 == 1:
        fltMedianOF = lstValuesOF[intMiddleOF]
    else:
        fltMedianOF = (
            lstValuesOF[intMiddleOF - 1] +
            lstValuesOF[intMiddleOF]
        ) / 2

    return float(fltMedianOF)


def main():

    lstSalesPricesOF = []

    strAnotherValueOF = "Y"

    while strAnotherValueOF == "Y":

        fltSalesPriceOF = getFloatInput(
            "Enter property sales value: "
        )

        lstSalesPricesOF.append(fltSalesPriceOF)

        while True:

            strAnotherValueOF = input(
                "Enter another value Y or N: "
            ).strip().upper()

            if strAnotherValueOF == "Y" or strAnotherValueOF == "N":
                break
            else:
                print("Error: Please enter Y or N.")

    lstSalesPricesOF.sort()

    print("\nProperty Sales Values:")

    intPropertyNumberOF = 1

    for fltSalesPriceOF in lstSalesPricesOF:

        print(
            f"Property {intPropertyNumberOF}: "
            f"${fltSalesPriceOF:,.2f}"
        )

        intPropertyNumberOF += 1

    fltMinimumOF = lstSalesPricesOF[0]
    fltMaximumOF = lstSalesPricesOF[0]

    for fltSalesPriceOF in lstSalesPricesOF:

        if fltSalesPriceOF < fltMinimumOF:
            fltMinimumOF = fltSalesPriceOF

        if fltSalesPriceOF > fltMaximumOF:
            fltMaximumOF = fltSalesPriceOF

    fltTotalOF = 0.0

    for fltSalesPriceOF in lstSalesPricesOF:
        fltTotalOF += fltSalesPriceOF

    intCountOF = len(lstSalesPricesOF)

    fltAverageOF = fltTotalOF / intCountOF

    fltMedianOF = getMedian(lstSalesPricesOF)

    fltCommissionOF = fltTotalOF * 0.03

    print(f"\nMinimum:    ${fltMinimumOF:,.2f}")
    print(f"Maximum:    ${fltMaximumOF:,.2f}")
    print(f"Total:      ${fltTotalOF:,.2f}")
    print(f"Average:    ${fltAverageOF:,.2f}")
    print(f"Median:     ${fltMedianOF:,.2f}")
    print(f"Commission: ${fltCommissionOF:,.2f}")


if __name__ == "__main__":
    main()
