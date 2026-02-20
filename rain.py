rain = input("Is it raining? ").lower()

if rain == "yes":
    wind = input("Is it windy? ").lower()
    if wind == "yes":
        print("It is too windy for an umbrella")
    else:
        print("Take an umbrella")
else:
    print("Enjoy your day")