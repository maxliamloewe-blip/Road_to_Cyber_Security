names = ["Tom","Ben","Sam"]
for i in names:
    print(i)
    if i == "Ben":
        break

print()

for i in names:
    if i == "Ben":
        continue
    print(i)

# While break exits a for loop, continue skips a sequence ( Line 1-10 ).