try:
    username=input("enter username: ")
    username=input("enter password: ")
    if username=="mahi" and password=="481":
        print("login successful")
    elif username=="" or password=="":
        raise ValueError("enpty input not allowed")
    else:
        print("invalid credentials")
except ValueError as e:
    print("error:",e)
finally:
    print("login process completed")