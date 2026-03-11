# ─────────────────────────────────────────
# UNIT CONVERTER
# ─────────────────────────────────────────


# ═══════════════════════════════════════
# TEMPERATURE CONVERSIONS
# ═══════════════════════════════════════

def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9


def celsius_to_kelvin(celsius):
    """Convert Celsius to Kelvin"""
    return celsius + 273.15


def kelvin_to_celsius(kelvin):
    """Convert Kelvin to Celsius"""
    return kelvin - 273.15


def fahrenheit_to_kelvin(fahrenheit):
    """Convert Fahrenheit to Kelvin"""
    celsius = fahrenheit_to_celsius(fahrenheit)
    return celsius_to_kelvin(celsius)


def kelvin_to_fahrenheit(kelvin):
    """Convert Kelvin to Fahrenheit"""
    celsius = kelvin_to_celsius(kelvin)
    return celsius_to_fahrenheit(celsius)


# ═══════════════════════════════════════
# LENGTH CONVERSIONS
# ═══════════════════════════════════════

def km_to_miles(km):
    """Convert Kilometers to Miles"""
    return km * 0.621371


def miles_to_km(miles):
    """Convert Miles to Kilometers"""
    return miles * 1.60934


def meters_to_feet(meters):
    """Convert Meters to Feet"""
    return meters * 3.28084


def feet_to_meters(feet):
    """Convert Feet to Meters"""
    return feet * 0.3048


def cm_to_inches(cm):
    """Convert Centimeters to Inches"""
    return cm * 0.393701


def inches_to_cm(inches):
    """Convert Inches to Centimeters"""
    return inches * 2.54


# ═══════════════════════════════════════
# WEIGHT CONVERSIONS
# ═══════════════════════════════════════

def kg_to_pounds(kg):
    """Convert Kilograms to Pounds"""
    return kg * 2.20462


def pounds_to_kg(pounds):
    """Convert Pounds to Kilograms"""
    return pounds * 0.453592


def grams_to_ounces(grams):
    """Convert Grams to Ounces"""
    return grams * 0.035274


def ounces_to_grams(ounces):
    """Convert Ounces to Grams"""
    return ounces * 28.3495


# ═══════════════════════════════════════
# MENU FUNCTIONS
# ═══════════════════════════════════════

def display_header():
    """Show program header"""
    print("\n" + "="*50)
    print("🔄  UNIVERSAL UNIT CONVERTER  🔄")
    print("="*50)


def display_main_menu():
    """Show main category menu"""
    print("\n┌─────────────────────────────┐")
    print("│     SELECT CATEGORY         │")
    print("├─────────────────────────────┤")
    print("│  1 → Temperature            │")
    print("│  2 → Length                 │")
    print("│  3 → Weight                 │")
    print("│  4 → Exit                   │")
    print("└─────────────────────────────┘")


def temperature_menu():
    """Handle temperature conversions"""
    print("\n┌─────────────────────────────────────┐")
    print("│   TEMPERATURE CONVERTER             │")
    print("├─────────────────────────────────────┤")
    print("│  1 → Celsius → Fahrenheit           │")
    print("│  2 → Fahrenheit → Celsius           │")
    print("│  3 → Celsius → Kelvin               │")
    print("│  4 → Kelvin → Celsius               │")
    print("│  5 → Fahrenheit → Kelvin            │")
    print("│  6 → Kelvin → Fahrenheit            │")
    print("│  7 → Back to Main Menu              │")
    print("└─────────────────────────────────────┘")
    
    choice = input("\nEnter choice (1-7): ").strip()
    
    if choice == "7":
        return
    
    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("❌ Invalid choice!")
        return
    
    try:
        value = float(input("Enter value to convert: "))
        
        if choice == "1":
            result = celsius_to_fahrenheit(value)
            print(f"\n✅ {value}°C = {round(result, 2)}°F")
        
        elif choice == "2":
            result = fahrenheit_to_celsius(value)
            print(f"\n✅ {value}°F = {round(result, 2)}°C")
        
        elif choice == "3":
            result = celsius_to_kelvin(value)
            print(f"\n✅ {value}°C = {round(result, 2)}K")
        
        elif choice == "4":
            result = kelvin_to_celsius(value)
            print(f"\n✅ {value}K = {round(result, 2)}°C")
        
        elif choice == "5":
            result = fahrenheit_to_kelvin(value)
            print(f"\n✅ {value}°F = {round(result, 2)}K")
        
        elif choice == "6":
            result = kelvin_to_fahrenheit(value)
            print(f"\n✅ {value}K = {round(result, 2)}°F")
    
    except ValueError:
        print("❌ Invalid input! Please enter a number.")


def length_menu():
    """Handle length conversions"""
    print("\n┌─────────────────────────────────────┐")
    print("│   LENGTH CONVERTER                  │")
    print("├─────────────────────────────────────┤")
    print("│  1 → Kilometers → Miles             │")
    print("│  2 → Miles → Kilometers             │")
    print("│  3 → Meters → Feet                  │")
    print("│  4 → Feet → Meters                  │")
    print("│  5 → Centimeters → Inches           │")
    print("│  6 → Inches → Centimeters           │")
    print("│  7 → Back to Main Menu              │")
    print("└─────────────────────────────────────┘")
    
    choice = input("\nEnter choice (1-7): ").strip()
    
    if choice == "7":
        return
    
    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("❌ Invalid choice!")
        return
    
    try:
        value = float(input("Enter value to convert: "))
        
        if choice == "1":
            result = km_to_miles(value)
            print(f"\n✅ {value} km = {round(result, 2)} miles")
        
        elif choice == "2":
            result = miles_to_km(value)
            print(f"\n✅ {value} miles = {round(result, 2)} km")
        
        elif choice == "3":
            result = meters_to_feet(value)
            print(f"\n✅ {value} m = {round(result, 2)} ft")
        
        elif choice == "4":
            result = feet_to_meters(value)
            print(f"\n✅ {value} ft = {round(result, 2)} m")
        
        elif choice == "5":
            result = cm_to_inches(value)
            print(f"\n✅ {value} cm = {round(result, 2)} inches")
        
        elif choice == "6":
            result = inches_to_cm(value)
            print(f"\n✅ {value} inches = {round(result, 2)} cm")
    
    except ValueError:
        print("❌ Invalid input! Please enter a number.")


def weight_menu():
    """Handle weight conversions"""
    print("\n┌─────────────────────────────────────┐")
    print("│   WEIGHT CONVERTER                  │")
    print("├─────────────────────────────────────┤")
    print("│  1 → Kilograms → Pounds             │")
    print("│  2 → Pounds → Kilograms             │")
    print("│  3 → Grams → Ounces                 │")
    print("│  4 → Ounces → Grams                 │")
    print("│  5 → Back to Main Menu              │")
    print("└─────────────────────────────────────┘")
    
    choice = input("\nEnter choice (1-5): ").strip()
    
    if choice == "5":
        return
    
    if choice not in ["1", "2", "3", "4"]:
        print("❌ Invalid choice!")
        return
    
    try:
        value = float(input("Enter value to convert: "))
        
        if choice == "1":
            result = kg_to_pounds(value)
            print(f"\n✅ {value} kg = {round(result, 2)} lbs")
        
        elif choice == "2":
            result = pounds_to_kg(value)
            print(f"\n✅ {value} lbs = {round(result, 2)} kg")
        
        elif choice == "3":
            result = grams_to_ounces(value)
            print(f"\n✅ {value} g = {round(result, 2)} oz")
        
        elif choice == "4":
            result = ounces_to_grams(value)
            print(f"\n✅ {value} oz = {round(result, 2)} g")
    
    except ValueError:
        print("❌ Invalid input! Please enter a number.")


# ═══════════════════════════════════════
# MAIN PROGRAM
# ═══════════════════════════════════════

def main():
    """Main program loop"""
    display_header()
    
    while True:
        display_main_menu()
        choice = input("\nEnter choice (1-4): ").strip()
        
        if choice == "1":
            temperature_menu()
        
        elif choice == "2":
            length_menu()
        
        elif choice == "3":
            weight_menu()
        
        elif choice == "4":
            print("\n" + "="*50)
            print("👋 Thank you for using Unit Converter!")
            print("="*50 + "\n")
            break
        
        else:
            print("❌ Invalid choice! Please enter 1-4.")


# Start the program
if __name__ == "__main__":
    main()
