# Q46. Accept five subject marks and display their total
total = 0
for i in range(1, 6):
    marks = float(input(f"Enter marks for subject {i}: "))
    total += marks

print("Total marks =", total)
