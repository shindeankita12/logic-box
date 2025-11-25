while True:
    print("\nSelect an option:")
    print("1. Generate a Pattern")
    print("2. Analyze a Range of Numbers")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
       
        try:
            rows = int(input("Enter the number of rows for the pattern: "))
            print("Pattern:")
            for i in range(1, rows + 1):
                print("*" * i)
        except ValueError:
            print("Invalid input. Please enter an integer for the number of rows.")
    elif choice == '2':
        
        try:
            start_range = int(input("Enter the start of the range: "))
            end_range = int(input("Enter the end of the range: "))

            total_sum = 0
            for num in range(start_range, end_range + 1):
                if num % 2 == 0:
                    print(f"Number {num} is Even")
                else:
                    print(f"Number {num} is Odd")
                total_sum += num
            print(f"Sum of all numbers from {start_range} to {end_range} is: {total_sum}")
        except ValueError:
            print("Invalid input. Please enter integers for the range.")
    elif choice == '3':
       
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please select 1, 2, or 3.")