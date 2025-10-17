def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles / 0.621371

def kg_to_pounds(kg):
    return kg * 2.20462

def pounds_to_kg(pounds):
    return pounds / 2.20462

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def usd_to_inr(usd):
    return usd * 83.20

def inr_to_usd(inr):
    return inr / 83.20


while True:
    print("\n📏 Metric Conversion Tool 📏")
    print("1) Kilometers to Miles")
    print("2) Miles to Kilometers")
    print("3) Kilograms to Pounds")
    print("4) Pounds to Kilograms")
    print("5) Celsius to Fahrenheit")
    print("6) Fahrenheit to Celsius")
    print("7) Dollar to Rupees")
    print("8) Rupees to Dollars")
    print("9) Exit")

    choice = input("Choose a conversion (1-7): ")

    if choice == '1':
        km = float(input("Enter distance in kilometers: "))
        print(f"{km} km is {km_to_miles(km):.2f} miles")
    
    elif choice == '2':
        miles = float(input("Enter distance in miles: "))
        print(f"{miles} miles is {miles_to_km(miles):.2f} km")
    
    # Add other elif options here

    elif choice == '7':
        usd = float(input("Enter amount in US Dollars: "))
        print(f"${usd} is ₹{usd_to_inr(usd):.2f}")

    elif choice == '8':
        inr = float(input("Enter amount in Indian Rupees: "))
        print(f"₹{inr} is ${inr_to_usd(inr):.2f}")

    elif choice == '9':
        print("Thank you for using the conversion tool! 📏")
        break

