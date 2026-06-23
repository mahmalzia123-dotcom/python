try:
    with open("file1.txt") as f:
      print(f.read())
     

    with open("file2.txt") as f:
     print(f.read())
     

    with open("file3.txt") as f:
      print(f.read())

except Exception as e:
    print(e)
    print("I will print no matter what happens")