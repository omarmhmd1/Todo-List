# Todo-List

The **Todo-List** repository is a simple task management application that helps you organize and keep track of your daily tasks. It allows you to manage your tasks efficiently by adding, editing, and removing them as needed.

## Features

- Add new tasks quickly and easily.
- Edit existing tasks.
- Delete tasks once completed.
- Simple and user-friendly interface.

## Technologies Used

- **HTML** and **CSS** for the user interface.
- **JavaScript** for interactivity.
- **Django Framework** for backend and database.

## How to Run the Project

Follow these steps to run the Django project locally on your machine.

### 1. Clone the repository
```bash
git clone https://github.com/omarmhmd1/Todo-List.git
cd toDoList
```
### 2. Create a virtual environment

It's recommended to use a virtual environment to keep dependencies isolated.
```bash
python -m venv venv
```
Activate the virtual environment:
.Windows
```bash
venv\Scripts\activate
```
.macOS/linux
```bash
source venv\bin\activate
```
### 3. Install Required Packages

If the project has a requirements.txt file, install dependencies:
```bash
pip install -r requirements.txt
```
If requirements.txt is missing, install Django and other dependencies manually.
### 4. Apply Database Migrations Create necessary database tables: 
```bash
python manage.py migrate
```
### 5. Create a Superuser (Optional) To access the Django admin panel:
```bash
python manage.py createsuperuser
```
Follow the prompts to set username, email, and password.
### 6. Run the Development Server Start the server:
```bash
python manage.py runserver
```
Open your browser at: http://127.0.0.1:8000/

Admin panel (if created) is usually at: http://127.0.0.1:8000/admin/
