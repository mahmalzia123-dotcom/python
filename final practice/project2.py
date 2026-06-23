def expense_tracker():
   
    a=int(input("Enter food expense:"))
    b=int(input("Enter transport expense:"))
    c=int(input("Enter fee expense:"))
    d=int(input("Enter tax expense:"))
    e=int(input("Enter bill expense:"))
    print(f"These are your total expenses: {a+b+c+d+e}")
    return a+b+c+d+e

result=expense_tracker()
with open("expense.txt","w") as f:
    f.write(str(result))
