
try:
    email = input("Enter email: ")

    if "@" not in email or "." not in email:
        raise Exception("Invalid email")

    print("Valid email")

except Exception as e:
    print(e)
