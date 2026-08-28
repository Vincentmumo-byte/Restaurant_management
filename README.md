# 🍽️ Restaurant Management System

A simple **Restaurant Management System built with Python** to manage basic restaurant operations, including **orders, tables, and staff**.

This project was my **first Python project that I pushed to GitHub**. I built it as a practical way to apply the Python concepts I was learning and to understand how different parts of a small software application work together.

---

## 📌 About the Project

The Restaurant Management System is a command-line application designed to simulate some of the basic operations involved in running a restaurant.

The application allows users to manage:

* 🍴 Restaurant orders
* 🪑 Restaurant tables
* 👨‍🍳 Staff information
* 💾 Restaurant data stored in a JSON file

The project focuses on practicing Python fundamentals, file handling, functions, modules, data structures, and basic application organization.

---

## ✨ Features

### 🍔 Order Management

The system allows restaurant orders to be managed through the application.

Users can perform operations such as:

* Create orders
* View orders
* Update order information
* Manage order status

### 🪑 Table Management

The application provides basic table management functionality.

Users can:

* View available tables
* Add tables
* Manage table information
* Track table availability

### 👨‍🍳 Staff Management

The system includes functionality for managing restaurant staff.

Staff information can be added, viewed, updated, and managed through the application.

### 💾 Data Storage

The project uses a **JSON file** to store restaurant information.

The main data file is:

```text
restaurant.json
```

This allowed me to practice reading from and writing data to files without initially using a database system.

---

## 🛠️ Technologies Used

* **Python**
* **JSON**
* **Git**
* **GitHub**
* **PyCharm / VS Code**

---

## 📂 Project Structure

```text
Restaurant_management/
│
├── main.py
├── database.py
├── order.py
├── staff.py
├── table.py
├── restaurant.json
│
└── RESTAURANT_MANAGE/
```

### File Description

| File              | Purpose                                     |
| ----------------- | ------------------------------------------- |
| `main.py`         | Main entry point of the application         |
| `database.py`     | Handles loading and saving application data |
| `order.py`        | Handles restaurant orders                   |
| `staff.py`        | Handles staff-related operations            |
| `table.py`        | Handles restaurant table operations         |
| `restaurant.json` | Stores restaurant data                      |

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Vincentmumo-byte/Restaurant_management.git
```

### 2. Navigate into the project

```bash
cd Restaurant_management
```

### 3. Run the application

```bash
python main.py
```

---

## 🖥️ How It Works

When the application starts, the user interacts with a menu through the terminal.

The menu provides access to different restaurant management functions.

The application reads existing information from `restaurant.json`, performs the requested operation, and saves changes back to the JSON file.

---

## 📚 What I Learned

Because this was my first project, the main goal was learning by building.

Through this project, I practiced:

* Python functions
* Variables and data types
* Lists and dictionaries
* Conditional statements
* Loops
* Exception handling
* Modules and imports
* Reading and writing JSON files
* Organizing Python code into different files
* Basic CRUD operations
* Debugging Python errors
* Using Git
* Creating and managing a GitHub repository
* Pushing code from my local computer to GitHub

One of the most valuable lessons was learning that **building a working application is very different from writing individual Python exercises**. The project required different pieces of code to work together.

---

## 🚧 Current Limitations

This is a beginner-level project and is **not intended to be a production restaurant management system**.

Some current limitations include:

* JSON is used instead of a dedicated database.
* There is no web-based interface.
* There is no user authentication.
* Testing is limited.
* The application is primarily command-line based.
* The architecture can be improved as my programming knowledge develops.

These limitations are intentional reflections of where I was when I built the project.

---

## 🔮 Future Improvements

As I continue developing my Python and backend development skills, I would improve this project by adding:

* [ ] MongoDB or PostgreSQL database
* [ ] User authentication
* [ ] Role-based access control
* [ ] REST API using FastAPI
* [ ] Automated tests with Pytest
* [ ] Better error handling
* [ ] Input validation
* [ ] Web-based frontend
* [ ] Restaurant sales reports
* [ ] Inventory management
* [ ] Employee management improvements
* [ ] Deployment

---

## 🎯 Project Status

**Completed — Beginner Project**

This project represents an important milestone in my programming journey because it was the **first project I successfully pushed to GitHub**.

The purpose was not to build a perfect production application, but to take the Python concepts I was learning and turn them into a functioning project.

---

## 👨‍💻 Author

**Meshack Muasya**

Learning Python and Backend Development.

GitHub: **Vincentmumo-byte**

---

## ⭐ Why This Project Matters

This project may be simple compared with the applications I intend to build in the future, but it represents where my programming journey started.

I plan to continue improving my skills by building increasingly complex applications and moving from simple Python applications toward **professional backend systems and APIs**.

