def calculate_minutes_left():
    try:
        hours = int(input("Enter hours (0-23): "))
        minutes = int(input("Enter minutes (0-59): "))
        
        if hours < 0 or hours > 23 or minutes < 0 or minutes > 59:
            print("Error: Please enter a valid time!\n")
            return False
        
        minutes_passed = hours * 60 + minutes
        minutes_left = 24 * 60 - minutes_passed
        
        print(f"Time left until the end of the day: {minutes_left} minutes\n")
        return True
        
    except ValueError:
        print("Error: Please enter numeric values!\n")
        return False

print("Program for calculating minutes left until the end of the day")
print("To exit, type 'exit'\n")

while True:
    result = calculate_minutes_left()
    
    if result:
        continue_calc = input("Would you like to perform another calculation? (yes/no):").lower()
        if continue_calc != 'yes':
            print("Goodbye!")
            break