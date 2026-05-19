# Library Management Flask Project

A basic Flask web application that uses CSV data to manage library records.

This project allows users to:

- Search using Book ID
- Search using Student ID
- View issued book details
- Calculate total fines
- Generate histogram graphs using Matplotlib

---

# Technologies Used

- Python
- Flask
- HTML
- Jinja2
- CSV
- Matplotlib

---

# Project Structure

library-project/
│
├── app.py
├── data.csv
├── requirements.txt
├── .gitignore
│
├── templates/
│   ├── index.html
│   ├── student.html
│   ├── book.html
│   └── error.html
│
├── static/
│   └── histogram.png
│
└── venv/

---

# Features

## Book ID Search

- Displays:
  - Student ID
  - Book Name
  - Days Issued
  - Fine
- Calculates total fine collected

## Student ID Search

- Displays:
  - Number of books issued
  - Average days issued
- Generates histogram visualization

---

# Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git