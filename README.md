# Campus-Pulse — Student Productivity and Campus Management System

Campus-Pulse is a student-focused productivity and campus management project. It combines a Python console application with a web-based interface to help students organize academic work and track selected daily activities.

## Project Components

### 1. Python Application

The Python application brings together five modules in one menu-driven program:

- **Attendance Tracker:** Calculates attendance percentage and estimates how many consecutive classes are needed to reach 75%, or how many future classes can be missed while remaining at or above 75%.
- **Academic Timeline:** Adds and displays assignments and college events with their start and deadline/event dates.
- **To-Do List:** Adds tasks, displays their status, marks tasks complete, and removes tasks.
- **Fitness Tracker:** Compares entered daily steps, sleep, water, and calorie values with user-entered targets.
- **Student Profile and Login:** Demonstrates a basic three-attempt login and displays a sample student profile.

### 2. Website

The web-based component is available through the Google Drive link below:

[Open Campus-Pulse Website](${websiteUrl})

> Note: This repository currently links to the website file hosted on Google Drive. The website source files are not mirrored in this repository.

## Repository Structure

```text
Campus-Pulse/
├── README.md
├── Python_Application/
│   └── campuspulse.py
└── Website/
    └── Website_Link.txt
```

## Technologies

- Python
- HTML
- CSS
- JavaScript

## How to Run the Python Application

1. Install Python 3.
2. Clone or download this repository.
3. Open the `Python_Application` folder in a terminal.
4. Run:

```bash
python campuspulse.py
```

5. Choose a module from the main menu.

## Demo Login

The sample profile login uses these demonstration credentials:

- **Username:** `student`
- **Password:** `pulse123`

These credentials are hard-coded for an academic demonstration. This is not a secure authentication system.

## Notes and Limitations

- Data entered into the console modules is held in memory and resets when the program exits.
- The academic timeline uses text dates and does not validate calendar dates.
- The fitness tracker treats every target as a goal to reach or exceed. Calorie targets may need different logic depending on the intended goal.
- The website is linked externally via Google Drive; its source files should be added to the `Website/` folder to make the repository self-contained.

## Project Objective

Campus-Pulse aims to provide students with a simple, accessible way to organize assignments, track attendance, manage tasks, and monitor selected daily goals in one place.
