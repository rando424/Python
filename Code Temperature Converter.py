#Name:Orando Francis
#Assignment:Temp Converter
#Reflections
#What i liked about the assignment:
#I liked learning how to convert temperature using Python
#
#What i struggled with:
#It was very tricky understanding the conditions and calculations

#Explain if/elif/else:
#If checks a condition, Elif checks another condition if the previous condition is false
#while Else runs when the other conditions are false.

#Three things i learned:
#   1. How to accept input from users
#   2. how to convert and round temperatures for C and F
#   3. How to use if/elif/else statements


print("Orando Francis Temp Converter:")
fltTemp_OOF = float(input("Enter a temperature: "))
strUnit_OOF = input("Is the temp F for Fahrenheit or C for Celsius? ")
if strUnit_OOF == "F" or strUnit_OOF == "f":
    if fltTemp_OOF > 212:
        print("Temp can not be > 212")
    else:
        fltCelsius_OOF = (5.0 / 9.0) * (fltTemp_OOF - 32)
        print("The Celsius equivalent is:", round(fltCelsius_OOF, 1))
elif strUnit_OOF == "C" or strUnit_OOF == "c":
    if fltTemp_OOF > 100:
        print("Temp can not be > 100")
    else:
        fltFahrenheit_OOF = ((9.0 / 5.0) * fltTemp_OOF) + 32
        print("The Fahrenheit equivalent is:", round(fltFahrenheit_OOF, 1))
else:
    print("Enter a F or C")



