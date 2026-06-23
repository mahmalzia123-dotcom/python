def calculator():
    try:
     a=int(input("Enter a number"))
     b=int(input("Enter a number"))
     op=input("Press the operator you want to use:")
     if(op=="+"):
         print(f"{a+b}")
     elif(op=="-"):
         print(f"{a-b}")
     elif(op=="/"):
         print(f"{a/b}")
     elif(op=="*"):
         print(f"{a*b}")
    except ZeroDivisionError:
         print("you are making a misatke")
    except ValueError:
        print("You cannot type alphabets sir sorry")

calculator()