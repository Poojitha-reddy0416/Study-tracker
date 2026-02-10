#study tracker
#inputs we need from the user
#user can add subjects and record hours studied
#it stores study details like subject name and time
#helps in building good study habits
#shows total study hous for the day

# Study Tracker - Robust Version

while True:
    print("\n----- Study Tracker -----")
    print("1. Add Study")
    print("2. View Study")
    print("3. Total Hours")
    print("4. Exit")

    choice = input("Enter choice: ")

   
    if choice == "1":
        subject = input("Enter subject: ")

        
        try:
            hours = float(input("Enter hours: "))
        except ValueError:
            print("Invalid input! Please enter numeric hours only.")
            continue

        
        with open("study.txt", "a") as file:
            file.write(subject + "," + str(hours) + "\n")

        print("Study added successfully!")

    
    elif choice == "2":
        try:
            with open("study.txt", "r") as file:
                print("\nSubject                 Hours")
                print("-------------------------------")
                for line in file:
                    # Split from right only once to handle commas in subject names
                    data = line.strip().rsplit(",", 1)
                    print(f"{data[0]:<22} {data[1]}")
        except FileNotFoundError:
            print("No study data found!")

    
    elif choice == "3":
        total = 0
        try:
            with open("study.txt", "r") as file:
                for line in file:
                    data = line.strip().rsplit(",", 1)
                    total += float(data[1])
            print(f"Total hours: {total}")
        except FileNotFoundError:
            print("No data to calculate!")

    
    elif choice == "4":
        print("Exiting program. Goodbye!")
        break

    
    else:
        print("Invalid choice! Please select 1-4.")
