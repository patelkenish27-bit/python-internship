class underageError(Exception):
    pass
try:
    age = int(input("Enter your age: "))
    if age < 18:
        raise underageError("You must be at least 18 years old.")
    else:
        print("you are eligible to votes.")
except underageError as e:
    print("Error:", e)
