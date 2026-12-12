temperature = int(input("What's the temperature in celcius: "))
if temperature > 0 and temperature < 31:
    print("The temperature is between 1 and 30 degree celcius")
if temperature < 0 or temperature > 35:
    print("The weather is not optimal")
if not temperature > 0:
    print("You will see you breath")

# Logical Operators allow you to be more precise ( Line 2-7 ).

# 1. and proves if all conditions are True ( Line 2 ).

# 2. or proves if atleast one condition is True ( Line 4 ).

# 3. not proves if conditions are False ( turns it around ) ( Line 6 ).