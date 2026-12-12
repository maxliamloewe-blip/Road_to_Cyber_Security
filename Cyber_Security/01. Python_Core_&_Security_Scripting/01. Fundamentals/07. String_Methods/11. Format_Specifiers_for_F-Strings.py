# Format specifiers allow you to manipulate variables in F-strings.

# Use format specifiers by typing a : after the variable.

# The most importmat: 

float = 3.796363663
print(f"1. The price is {float:.2f}$")

# 1. .Nf allows you to determine the amount of decimalm places, for a number ( Line 8 ).

million = 1000000
print(f"2. {million:,}")
print(f"2. {million * 10:_}")

# 2. a , or an _ allows you to seperate the thousand marks with a , or an _ ( Line 13 & 14  ).

print(f"3. {float:.10%}")

# 3. .N% allows you to turn a float into procent and determien the amount of decimal places with an int ( Line 18 ).


print(f"4. {million:+}")

# 4. + adds a + at the start of the variable ( Line 23 ).

greet = "Hi"
print(f"5. {greet:03}")

# 5. :0N adds 0's at the end based on the number of characters ( Line 29 ).

print(f"6.{greet:>10}")
print(f"6.{greet:<10}")
print(f"6.{greet:^10}")

# 06. :> alligns text to the right, :> to the left & ^ centers text ( Line 32-34 ).

# Distance with number ( Line 32-34 ).

