username=str(input("Enter your username: "))
password=str(input("Enter your password: "))
if username == "admin":
    if password == "admin123":
        print("Login successful. Welcome, admin!")
    else:
        print("Incorrect password. Access denied.")