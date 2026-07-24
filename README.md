# Expense-Tracker-Pro
 a modern personal finance dashboard with expense tracking, spending visualization, monthly reports, and import/export features.
It is designed as a beginner-to-intermediate Python project that demonstrates GUI development, database handling, validation, and basic financial record management.

## Features

- Add new expenses with:
  - Amount
  - Category
  - Date
  - Payment mode
  - Note
- Store data permanently using SQLite
- View all expenses in a table
- Delete selected expenses
- Show total spending
- Show total number of entries

## Tech Stack

- Python
- Tkinter
- SQLite3
- ttk

## Project Structure

```text
expense-tracker-pro/
├── expense_tracker_pro.py
├── expenses.db
├── README.md
└── requirements.txt
```

## How to Run

1. Make sure Python is installed.
2. Download or clone this repository.
3. Open the project folder in VS Code or terminal.
4. Run the file:

```bash
python expense_tracker_pro.py
```

## Requirements

This project uses only built-in Python libraries:

- tkinter
- sqlite3
- datetime

So in most cases, no extra installation is needed.

## Database Fields

The SQLite database stores the following fields:

- `id`
- `amount`
- `category`
- `expense_date`
- `payment_mode`
- `note`

## Learning Outcomes

This project helps practice:

- Python GUI development with Tkinter
- Form handling and input validation
- SQLite database operations
- Treeview table display
- CRUD basics (Create, Read, Delete)
- Writing beginner-friendly structured applications

## Future Improvements

Planned upgrades for Version 2 and Version 3:

- Edit existing expenses
- Search and filter by category/date
- Monthly spending summary
- Pie chart and bar chart visualization
- Export data to CSV
- Budget limit warning
- Better UI styling

## Screenshot

Add a screenshot here after running the app.

```md

```
## Author

Salman Quadri






## Author

Made by Salman Quadri
