a=100

def func():
    global a
    a=20
    print(a)

func()
print(a)