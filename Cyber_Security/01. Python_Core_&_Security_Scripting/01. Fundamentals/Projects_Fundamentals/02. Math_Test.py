print("/// Math Test ///")
print()
answer_1 = int(input("1) 10-20 : "))
solution_1 = 10-20
print()
answer_2 = float(input("2) 10/8 : "))
solution_2 = 10/8
print()
answer_3 = float(input("3) c = 10 ; h = 5 . Calculate the surface: "))
solution_3 = (10*5)/2
score = 0
print()
if answer_1 == solution_1:
    print("Answer 1 is correct")
    score += 1 
else: 
    print("Answer 1 is false")
if answer_2 == solution_2:
    print("Answer 2 is correct")
    score += 1
else:
    print("Answer 2 is false")
    score += 1
if answer_3 == solution_3:
    print("Answer 3 is correct")
    score += 1
else:
    print("Amswer 3 is false")

if score == 3:
    rating = "Great Job"
elif score == 2:
    rating = "Good"
elif score == 1:
    rating = "Bad"
elif score == 0:
    rating = "Are you slow?"

print()
print("TEST SCORE:")
print(f"{score}/3")
print(f"{rating}")