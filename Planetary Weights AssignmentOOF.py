# Name: Orando Francis
# Assignment: Planetary Weights
# ==============================================================================

# Named Constants for Surface Gravity Factors
MERCURY_GRAVITY = 0.38
VENUS_GRAVITY = 0.91
MOON_GRAVITY = 0.165
MARS_GRAVITY = 0.38
JUPITER_GRAVITY = 2.34
SATURN_GRAVITY = 0.93
URANUS_GRAVITY = 0.92
NEPTUNE_GRAVITY = 1.12
PLUTO_GRAVITY = 0.062

# Prompt the user for input using the required naming conventions
s_NameOOF = input("What is your name: ")
f_EarthWeightOOF = float(input("What is your weight: "))

# Calculate the weight for each planet/satellite
f_WeightMercuryOOF = f_EarthWeightOOF * MERCURY_GRAVITY
f_WeightVenusOOF = f_EarthWeightOOF * VENUS_GRAVITY
f_WeightMoonOOF = f_EarthWeightOOF * MOON_GRAVITY
f_WeightMarsOOF = f_EarthWeightOOF * MARS_GRAVITY
f_WeightJupiterOOF = f_EarthWeightOOF * JUPITER_GRAVITY
f_WeightSaturnOOF = f_EarthWeightOOF * SATURN_GRAVITY
f_WeightUranusOOF = f_EarthWeightOOF * URANUS_GRAVITY
f_WeightNeptuneOOF = f_EarthWeightOOF * NEPTUNE_GRAVITY
f_WeightPlutoOOF = f_EarthWeightOOF * PLUTO_GRAVITY

# Print introductory line ensuring the single quote in "Solar System's" is included
print(f"\n{s_NameOOF} here is your weight on the Solar System's planets:\n")

# Output the formatted weights (aligned colons and 10-position right-aligned floats)
print(f"Weight on {'Mercury:':<9}{f_WeightMercuryOOF:10.2f}")
print(f"Weight on {'Venus:':<9}{f_WeightVenusOOF:10.2f}")
print(f"Weight on {'Moon:':<9}{f_WeightMoonOOF:10.2f}")
print(f"Weight on {'Mars:':<9}{f_WeightMarsOOF:10.2f}")
print(f"Weight on {'Jupiter:':<9}{f_WeightJupiterOOF:10.2f}")
print(f"Weight on {'Saturn:':<9}{f_WeightSaturnOOF:10.2f}")
print(f"Weight on {'Uranus:':<9}{f_WeightUranusOOF:10.2f}")
print(f"Weight on {'Neptune:':<9}{f_WeightNeptuneOOF:10.2f}")
print(f"Weight on {'Pluto:':<9}{f_WeightPlutoOOF:10.2f}")


# Reflection: 
#   * Share what you liked about this assignment?
#     Learning how to format and align text and numeric outputs precisely 
#     using format specifiers.
#   * Share what you struggled with?
#     It was tricky to get the colons to line up perfectly while keeping 
#     the numbers right aligned within their 10 position fields.
#   * Explain how you used Python's formatting options to get everything lined up 
#     as in the sample output later in these instructions?
#     I used f strings where the planet label with its colon is left aligned to a 
#     width of 9 characters ({'Mercury:':<9}), and the calculated floating point 
#     weight is right aligned to a width of 10 characters with 2 decimal places (:10.2f).
#   * Share your top 3 things you learned on this assignment (must list 3):
#     1. How to declare and use named constants for fixed values.
#     2. How to use advanced alignment and width specifiers in Python f strings.
#     3. How to apply strict variable naming conventions with type prefixes and initials.

