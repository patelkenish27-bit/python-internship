light=str(input("Enter the color of the traffic light (red, yellow, green): "))
if light == "red":
    print("Stop! The light is red.")
elif light == "yellow":
    print("Caution! The light is yellow.")
elif light == "green":
    print("Go! The light is green.")
else:
    print("Invalid input. Please enter a valid traffic light color (red, yellow, green).")
    