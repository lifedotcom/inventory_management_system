📦 Inventory Management System (Flask + MySQL)
📖 Project Overview

The Inventory Management System is a web-based application developed using Flask (Python) and MySQL.
It helps manage products, track inventory levels, handle sales, and maintain sales history efficiently.

This project is designed as a mini project for academic purposes and demonstrates CRUD operations, database integration, and AJAX-based dynamic updates.

🎯 Objectives

Manage product inventory (Add, View, Update, Delete)

Prevent duplicate product entries

Handle product sales

Automatically update stock after sales

Maintain sales history

Provide user-friendly interaction without page reloads

🛠️ Technologies Used

Frontend: HTML, CSS, JavaScript (AJAX)

Backend: Python (Flask)

Database: MySQL

Server: Flask Development Server

⚙️ Minimum System Requirements
Hardware Requirements

Processor: Intel i3 or above

RAM: 4 GB minimum

Storage: 1 GB free space

Software Requirements

Operating System: Windows / Linux / macOS

Python: 3.9 or above

MySQL Server: 5.7 or above

Browser: Google Chrome / Firefox

Code Editor: VS Code / PyCharm (recommended)

📁 Project Structure
inventory/
│
├── app.py
├── db_config.py
├── database.sql
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
Features Implemented
✅ Product Management

Add new products

Prevent duplicate product IDs

Update existing products

Delete products

View product list dynamically

✅ Sales Module

Sell products

Prevent selling more than available stock

Automatically reduce inventory quantity

Record each sale with date and time

Display sales history

✅ Data Validation & Safety

Duplicate product prevention

Update allowed only for existing products

Clear error and success messages

SQL Injection safe queries

🔄 Application Flow

User adds a product to inventory

System checks for duplicate product ID

Products are displayed dynamically

User edits or deletes products

User sells a product

Stock is automatically updated

Sale is recorded in sales history