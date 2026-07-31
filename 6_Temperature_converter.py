import time

def Celsius_to_Fahrenheit(celsius):
    return (celsius * 9/5) + 32

def Celsius_to_Kelvin(celsius):
    return celsius + 273.15

def Fahrenheit_to_Celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9 

def Fahrenheit_to_Kelvin(fahrenheit):
    return (fahrenheit - 32) * 5/9 + 273.15

def Kelvin_to_Celsius(kelvin):
    return kelvin - 273.15

def Kelvin_to_Fahrenheit(kelvin):
    return (kelvin - 273.15) * 9/5 + 32

def show_menu():
    print("\n--- Temperature Converter Menu ---")
    print("1. Celsius To Fahrenheit & Kelvin")
    print("2. Fahrenheit To Celsius & Kelvin")
    print("3. Kelvin To Celsius & Fahrenheit")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Enter your choice (1/2/3/4): ")

    if choice == '1':
        celsius = float(input("Enter Temperature in Celsius: "))
        print(f"Fahrenheit : {Celsius_to_Fahrenheit(celsius):.2f}")
        print(f"Kelvin     : {Celsius_to_Kelvin(celsius):.2f}")

    elif choice == '2':
        fahrenheit = float(input("Enter Temperature in Fahrenheit: "))
        print(f"Celsius    : {Fahrenheit_to_Celsius(fahrenheit):.2f}")
        print(f"Kelvin     : {Fahrenheit_to_Kelvin(fahrenheit):.2f}")

    elif choice == '3':
        kelvin = float(input("Enter Temperature in Kelvin: "))
        print(f"Celsius    : {Kelvin_to_Celsius(kelvin):.2f}")
        print(f"Fahrenheit : {Kelvin_to_Fahrenheit(kelvin):.2f}")

    elif choice == '4':
        print("Exiting the program...")
        break

    else:
        print("Invalid Choice. Please select a valid option.")
