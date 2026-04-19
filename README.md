 🎓 SRM Study Portal Management System

## 📌 Overview

The **SRM Study Portal** is a desktop-based academic management system developed using Python and Tkinter. It provides a centralized platform for students to access study materials, track academic performance (SGPA/CGPA), and view important notices.

The system also includes an **admin module** for managing notes, subjects, and announcements, making it a complete academic resource management solution.

---

## 🎯 Objectives

* Provide centralized access to study materials
* Simplify academic performance tracking (SGPA/CGPA)
* Enable efficient sharing of notes and resources
* Implement role-based access (Admin/User)
* Manage academic announcements effectively

---

## 🚀 Key Features

### 👨‍🎓 Student Features

* 📘 Access study materials semester-wise
* 📂 View and open uploaded notes/files
* 📊 SGPA and CGPA calculator
* 📢 View latest notices and announcements

### 🔐 Admin Features

* Secure admin login system
* Upload notes (PYQ, UNIT, STRATEGY)
* Add subjects dynamically
* Manage notices and announcements

### 📊 Academic Tools

* SGPA calculator based on credit and grade points
* CGPA calculator across semesters

---

## 🛠️ Technology Stack

### Core Technologies

* Python
* Tkinter (GUI)
* SQLite (Database)

### Additional Libraries

* ttk (UI styling)
* filedialog (file handling)
* shutil (file management)

---

## 🏗️ System Architecture

The system follows a modular structure:

1. **GUI Layer (Tkinter)**

   * Handles user interaction
   * Provides navigation between modules

2. **Application Logic**

   * Controls workflows (login, upload, calculations)
   * Manages data processing

3. **Database Layer (SQLite)**

   * Stores users, subjects, notes, and notices

4. **File Storage System**

   * Stores uploaded study materials locally

---

## 🗄️ Database Schema

### Tables:

* **users**

  * email (Primary Key)
  * password
  * role

* **subject**

  * id
  * name
  * semester

* **notes**

  * id
  * title
  * type
  * filename
  * subject_id

* **notice**

  * id
  * title
  * description
  * date

---

## 🔄 Workflow

### Student Flow

1. Open application
2. Select semester
3. Choose subject
4. View/download notes
5. Access SGPA/CGPA calculator
6. View notices

### Admin Flow

1. Login using credentials
2. Upload notes with subject and semester
3. Add notices
4. Manage academic content

---

## 📂 Project Structure

```id="d3nq7p"
project/
│── portal.db              # SQLite database
│── uploads/               # Stored notes/files
│── main.py                # Main application file
```

---

## ⚙️ Installation & Setup

### Prerequisites

* Python 3.x

### Steps

1. Clone the repository

```id="p9zv0m"
git clone https://github.com/your-username/srm-study-portal.git
```

2. Navigate to project directory

```id="w2x7b1"
cd srm-study-portal
```

3. Run the application

```id="q4m8ls"
python main.py
```

---

## 🔑 Default Admin Credentials

```id="j7x2mn"
Email: admin@srm.edu
Password: admin123
```

---

## 🧠 Core Functionalities

### 📘 Study Resource Management

* Organizes notes by semester and subject
* Allows file upload and retrieval

### 📊 Academic Performance Calculation

* Uses grade-point mapping to compute SGPA/CGPA
* Supports dynamic input of courses and credits

### 📢 Notice Management

* Displays announcements with date
* Admin can add new notices dynamically

---

## ⚠️ Limitations

* Desktop-based (no web access)
* Basic authentication (no encryption)
* Local file storage only (no cloud integration)

---

## 🔮 Future Enhancements

* Convert to web-based system (Flask/Django)
* Add student login system
* Cloud storage integration
* File categorization and search
* Improved UI/UX with modern frameworks

---



## 👤 Author

**Reshma A**
