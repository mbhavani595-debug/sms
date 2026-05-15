# 🎓 Student Database Management System

## 📌 Project Description

The **Student Database Management System** is a Python desktop application developed using **Tkinter (GUI)** and **SQLite (Database)**. It is designed to manage student academic and personal information in a structured, secure, and user-friendly manner.

This system follows a **role-based access model**, where faculty and students have different permissions to ensure data security and controlled access.

The application demonstrates integration of GUI development, database management, authentication, and access control in Python, making it suitable for academic and learning purposes.

---

## ✨ Features

### 👤 Authentication System
- Secure login system using email and password
- Only institutional emails (`@klu.ac.in`) are allowed
- Role detection system:
  - **Faculty** → Email contains both letters and numbers
  - **Student** → Email contains only numeric characters before `@`

---

### 🎓 Student Management System
- Add new student records with complete details
- Update existing student information
- Search student details using Register Number
- View all student records in a structured table (Treeview)
- Delete student records (faculty only)

---

### 🔍 Advanced Filtering System
- Filter students based on:
  - Pincode
  - District
  - State
  - Branch
  - Degree
  - Blood Group
  - Year
  - SSLC, HSC, CGPA
  - Current Semester
  - Arrears

- Supports:
  - Exact value search
  - Text-based search
  - Range-based filtering (e.g., 60–90)

---

### 🔐 Role-Based Access Control
- 👨‍🏫 Faculty can:
  - Add students
  - Update students
  - Delete students
  - View full database

- 👨‍🎓 Students can:
  - View and search records only

---

### 📊 Database System
- Built using SQLite (lightweight local database)
- Two main tables:
  - **students** → Stores all student information
  - **audit_log** → Tracks system activities

---

### 🧾 Audit Logging System
Tracks all important actions:
- Add student
- Update student
- Delete student

Stores:
- User email
- Action performed
- Register number
- Timestamp

---

### 🖥️ User Interface (UI)
- Built using Tkinter + ttk
- Dark-themed interface
- Treeview table for structured display
- Horizontal and vertical scrolling support
- Consistent UI across all modules

---

## 🧠 Key Highlights

- Fully offline desktop application
- Lightweight and fast execution
- Beginner-friendly Python project
- Demonstrates real-world CRUD operations
- Combines GUI + Database + Security concepts

---

## 🏫 Where This Project Can Be Used

This system can be used in:

- 🎓 Colleges and Universities for managing student records
- 🏢 Department-level administration (ECE, CSE, etc.)
- 🧾 Academic office record management
- 📊 School and institution-level data handling systems
- 💻 Educational learning project for Python and database concepts

It is especially useful where manual record keeping needs to be replaced with a simple digital system.

---

## 🎯 Purpose of the Project

This project was developed to:
- Learn Python GUI development using Tkinter
- Understand SQLite database operations
- Implement role-based access control
- Build a real-world student management system
- Improve software development and problem-solving skills
