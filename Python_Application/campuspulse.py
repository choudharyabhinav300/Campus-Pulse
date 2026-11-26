# ==========================================
#          CAMPUSPULSE APPLICATION
# ==========================================


# 1. ATTENDANCE TRACKER

def calculate_attendance(attended, conducted):
    if conducted == 0:
        return 0

    percentage = (attended / conducted) * 100
    return percentage


def show_attendance_advice(attended, conducted):
    percentage = calculate_attendance(attended, conducted)

    print("\n--- ATTENDANCE SUMMARY ---")
    print("Classes attended:", attended)
    print("Classes conducted:", conducted)
    print("Attendance:", round(percentage, 2), "%")

    if percentage < 75:
        required = 0

        while ((attended + required) / (conducted + required)) * 100 < 75:
            required += 1

        print("You are below the 75% requirement.")
        print("Attend the next", required, "classes continuously to reach 75%.")

    else:
        skippable = 0

        while True:
            new_percentage = (attended / (conducted + skippable + 1)) * 100

            if new_percentage >= 75:
                skippable += 1
            else:
                break

        print("You have reached the 75% requirement.")
        print("Maximum upcoming classes you can skip:", skippable)


def attendance_tracker():
    print("\n===== CAMPUSPULSE ATTENDANCE TRACKER =====")

    attended = int(input("Enter classes attended: "))
    conducted = int(input("Enter total classes conducted: "))

    if attended < 0 or conducted < 0:
        print("Please enter non-negative numbers.")

    elif attended > conducted:
        print("Error: attended classes cannot exceed conducted classes.")

    else:
        show_attendance_advice(attended, conducted)


# 2. ACADEMIC TIMELINE

def add_item(items, item_type):
    print("\nAdd", item_type)

    title = input("Enter title: ").strip()
    start_date = input("Enter start date (DD-MM-YYYY): ").strip()
    end_date = input("Enter deadline/event date (DD-MM-YYYY): ").strip()

    if title == "" or start_date == "" or end_date == "":
        print("All fields are required.")

    else:
        items.append([title, start_date, end_date, item_type])
        print(item_type, "added successfully.")


def display_items(items):
    print("\n===== ACADEMIC TIMELINE =====")

    if len(items) == 0:
        print("No assignments or events have been added.")

    else:
        for number in range(len(items)):
            item = items[number]

            print("\n", number + 1, ".", item[0])
            print("Category:", item[3])
            print("Starts:", item[1])
            print("Deadline / Date:", item[2])


def academic_timeline():
    print("\n===== CAMPUSPULSE ACADEMIC TIMELINE =====")

    items = [
        ["Python Project", "20-11-2026", "05-12-2026", "Assignment"],
        ["Digital Design Lab", "22-11-2026", "29-11-2026", "Assignment"],
        ["Tech Fest", "01-12-2026", "03-12-2026", "College Event"]
    ]

    while True:
        print("\n1. Add assignment")
        print("2. Add college event")
        print("3. View timeline")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_item(items, "Assignment")

        elif choice == "2":
            add_item(items, "College Event")

        elif choice == "3":
            display_items(items)

        elif choice == "4":
            print("Exiting academic timeline.")
            break

        else:
            print("Invalid choice. Please try again.")


# 3. TO-DO LIST

def show_tasks(tasks):
    print("\n===== MY TO-DO LIST =====")

    if len(tasks) == 0:
        print("Your task list is empty.")

    else:
        for index in range(len(tasks)):

            if tasks[index][1] == "Done":
                status = "[Completed]"
            else:
                status = "[Pending]"

            print(index + 1, ".", tasks[index][0], status)


def add_task(tasks):
    task_name = input("Enter a task: ").strip()

    if task_name == "":
        print("Task name cannot be empty.")

    else:
        tasks.append([task_name, "Pending"])
        print("Task added.")


def complete_task(tasks):
    show_tasks(tasks)

    if len(tasks) > 0:
        number = int(input("Enter task number to complete: "))

        if number >= 1 and number <= len(tasks):
            tasks[number - 1][1] = "Done"
            print("Task marked as completed.")

        else:
            print("Invalid task number.")


def remove_task(tasks):
    show_tasks(tasks)

    if len(tasks) > 0:
        number = int(input("Enter task number to remove: "))

        if number >= 1 and number <= len(tasks):
            removed = tasks.pop(number - 1)
            print("Removed:", removed[0])

        else:
            print("Invalid task number.")


def todo_list():
    print("\n===== CAMPUSPULSE TO-DO LIST =====")

    tasks = [
        ["Revise Python loops", "Pending"],
        ["Complete Digital Design assignment", "Done"]
    ]

    while True:
        print("\n1. Add task")
        print("2. View tasks")
        print("3. Mark task completed")
        print("4. Remove task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            show_tasks(tasks)

        elif choice == "3":
            complete_task(tasks)

        elif choice == "4":
            remove_task(tasks)

        elif choice == "5":
            print("Exiting to-do list.")
            break

        else:
            print("Invalid choice.")


# 4. FITNESS TRACKER

def calculate_progress(actual, target):
    if target <= 0:
        return 0

    percentage = (actual / target) * 100
    return percentage


def show_progress(name, actual, target, unit):
    percentage = calculate_progress(actual, target)

    print(name, ":", actual, unit, "/", target, unit)
    print("Goal completed:", round(percentage, 2), "%")

    if percentage >= 100:
        print("Goal achieved!")

    else:
        remaining = target - actual
        print("Remaining:", round(remaining, 2), unit)


def fitness_tracker():
    print("\n===== CAMPUSPULSE FITNESS TRACKER =====")
    print("Enter your daily progress and targets.")

    steps = int(input("Steps completed: "))
    step_goal = int(input("Daily step goal: "))

    sleep = float(input("Hours slept: "))
    sleep_goal = float(input("Daily sleep goal (hours): "))

    water = float(input("Water consumed (litres): "))
    water_goal = float(input("Daily water goal (litres): "))

    calories = int(input("Calories consumed: "))
    calorie_goal = int(input("Daily calorie target: "))

    if (steps < 0 or sleep < 0 or water < 0 or calories < 0 or
            step_goal <= 0 or sleep_goal <= 0 or
            water_goal <= 0 or calorie_goal <= 0):

        print("Enter non-negative progress values and positive goals.")

    else:
        print("\n===== DAILY FITNESS REPORT =====")

        show_progress("Steps", steps, step_goal, "steps")
        show_progress("Sleep", sleep, sleep_goal, "hours")
        show_progress("Water", water, water_goal, "litres")
        show_progress("Calories", calories, calorie_goal, "kcal")


# 5. STUDENT PROFILE AND LOGIN

def display_profile(name, student_id, branch, semester, email):
    print("\n===== STUDENT PROFILE =====")
    print("Name:", name)
    print("Student ID:", student_id)
    print("Branch:", branch)
    print("Semester:", semester)
    print("Email:", email)


def login():
    print("\n===== CAMPUSPULSE LOGIN =====")

    correct_username = "student"
    correct_password = "pulse123"

    attempts = 3

    while attempts > 0:
        username = input("Username: ")
        password = input("Password: ")

        if username == correct_username and password == correct_password:
            print("\nLogin successful. Welcome to CampusPulse!")
            return True

        else:
            attempts = attempts - 1
            print("Incorrect username or password.")
            print("Attempts remaining:", attempts)

    print("Too many failed attempts. Login stopped.")
    return False


def student_profile():
    if login():
        profile = (
            "Demo Student",
            "BU2026CSE001",
            "CSE",
            "Semester 1",
            "student@example.com"
        )

        display_profile(
            profile[0],
            profile[1],
            profile[2],
            profile[3],
            profile[4]
        )


# ==========================================
#             MAIN APPLICATION
# ==========================================

def main():
    print("\n========================================")
    print("       WELCOME TO CAMPUSPULSE")
    print("========================================")

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Attendance Tracker")
        print("2. Academic Timeline")
        print("3. To-Do List")
        print("4. Fitness Tracker")
        print("5. Student Profile and Login")
        print("6. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            attendance_tracker()

        elif choice == "2":
            academic_timeline()

        elif choice == "3":
            todo_list()

        elif choice == "4":
            fitness_tracker()

        elif choice == "5":
            student_profile()

        elif choice == "6":
            print("\nThank you for using CampusPulse!")
            print("Exiting application.")
            break

        else:
            print("Invalid choice. Please select between 1 and 6.")


main()
