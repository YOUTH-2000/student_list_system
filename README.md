# Student List System

## Project Description
Student List System is a web-based application built using Django that allows users to manage student information. The system supports full CRUD operations(Create,Read, Update, Delete)


## Features
- Add new student records
- View all students
- Update student information
- Delete student records
- Responsive UI using Bootstrap

## Technologies Used
- Backend:Python,Django
- Frontend:HTML, Bootstrap


## Project Setup & Installation

### Step 1: Check Python
- Make sure Python is installed: 
  - python --version 

### Step 2: Check pip
- Make sure pip (Python package manager) is installed:
  -pip --version

### Step 3: Install virtualenvwrapper-win
- This helps manage virtual environments:
  - pip install virtualenvwrapper-win 

### Step 4: Create a new virtual environment
- mkvirtualenv your_env_name
  - Replace your_env_name with anything you want
  - This creates an isolated Python environment for your project

### Step 5: Install Django
- pip install django

### Step 6: Create project folder
- mkdir project_name
  - cd project_name

### Step 7: Start Django project
- django-admin startproject app_name
  - Replace app_name with your project's main app name

### Step 8: Run the development server
- python manage.py runserver
  - Open browser: http://127.0.0.1:8000/
  - You should see the Django welcome page

### Step 9: Start a Django app
- python manage.py startapp app_name
  - Replace app_name with the app name(like studentlistsApp)

### Step 10: Make migrations
- python manage.py makemigrations
- python manage.py migrate
  - This prepares Django database tables(even if you don't use DB now, it's required)

## Author
Moth Moth Thet Lwin