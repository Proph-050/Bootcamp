# Ask the user if it is raining and convert input to lowercase
rain = input("Is it raining? ").lower()

# Check if it is raining
if rain == "yes":
    # Ask the user if it is windy and convert input to lowercase
    wind = input("Is it windy? ").lower()
    # Check if it is too windy for an umbrella
    if wind == "yes":
        print("It is too windy for an umbrella")
    else:
        print("Take an umbrella")
else:
    print("Enjoy your day")