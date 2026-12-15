# 10. sorted()

food = ["Ramen","Taco"]
original_food = sorted(food)
food.append("Sushi")
for i in original_food:
    print(i)

# sorted() captures a list without processing new changes ( Line 3 ).

# original_food captures the list in line 3, as the changes occur of food occur later.