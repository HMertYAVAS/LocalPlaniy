# Ubuntu Planner

A modern task management application built with GTK4 and Libadwaita.

![GTK4](https://img.shields.io/badge/GTK-4.0-blue)
![Python](https://img.shields.io/badge/Python-3.12-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Features

- ✅ **Task Management**: Create tasks with title, description, date, and category
- 📊 **Status Tracking**: Not Started, In Progress, Completed, Cancelled statuses
- 🏷️ **Categories**: Create, delete, and filter custom categories
- 📅 **Calendar**: Task planning with date picker
- ✏️ **Quick Editing**: Change status and category directly from the list
- 🎨 **Modern UI**: Libadwaita-compatible, responsive design

## Installation

### Requirements

```bash
# Ubuntu/Debian
sudo apt install python3-gi python3-gi-cairo gir1.2-gtk-4.0 gir1.2-adw-1

# Fedora
sudo dnf install python3-gobject gtk4 libadwaita

# Arch Linux
sudo pacman -S python-gobject gtk4 libadwaita




# Clone the repository
git clone https://github.com/username/ubuntu-planner.git
cd ubuntu-planner

# Launch the application
python3 app.py



## Project Structure

ubuntu-planner/
├── app.py                 # Main application entry
├── window.py              # Main window
├── constants.py           # Constants and configuration
├── widgets/               # UI components
│   ├── task_row.py        # Task row widget
│   ├── task_form.py       # Task creation form
│   ├── category_sidebar.py # Category sidebar
│   └── status_badge.py    # Status badge
├── dialogs/               # Dialog windows
│   ├── calendar_dialog.py # Calendar picker
│   ├── add_category_dialog.py # Add category
│   └── edit_task_dialog.py # Edit task
├── models/                # Data models
│   ├── task.py            # Task data operations
│   └── category.py        # Category data operations
└── README.md





Usage
Adding a Task
Enter task name in the title field
Optionally add a description
Select status and category
Pick a date (default: Today)
Click "Add Task" button
Changing Status
Click the icon on the left of the task to open status menu
Select new status (Not Started, In Progress, Completed, Cancelled)
Changing Category
Click the category button below the task
Select new category from the list
Category Management
Click "+" button in left sidebar to add new category
Click trash icon next to category to delete it
Data Storage
Tasks: advanced_tasks.json
Categories: categories.json
Contributing
Fork the repository
Create a feature branch (git checkout -b feature/new-feature)
Commit your changes (git commit -am 'Add new feature')
Push to the branch (git push origin feature/new-feature)
Open a Pull Request