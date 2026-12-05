Personal Expense Tracker

IT145 – Introduction to Programming  
Lesson 16 – Final Project  
Student: Guilherme Pereira

Project Description

The Personal Expense Tracker is a web application that helps users record, organize, and monitor their daily expenses in one place.

Features

- Add expenses with a description, amount, category, and date.
- Display recorded expenses in an organized table.
- Automatically calculate and update total expenses.
- Delete unwanted expense records.
- Store expense information using a SQLite database.
- Provide a simple and responsive user interface.

Technologies Used

- Python – Application logic.
- Flask – Web framework and routes.
- SQLite – Database management.
- HTML – Website structure.
- CSS – Website design and layout.
- JavaScript – Interactive website functionality.

Installation and Setup

1. Install Python 3 and Git on your computer.

2. Open a terminal.

3. Clone the repository:

git clone https://github.com/GuilhermeSilvaBUC/IT145-Expense-Tracker.git

4. Open the project folder:

cd IT145-Expense-Tracker

5. Install the required dependencies:

python -m pip install -r requirements.txt

6. Start the application:

python app.py

7. Open your browser and visit:

http://127.0.0.1:5000

Project Structure

- app.py – Main Flask application.
- templates/index.html – Main website page.
- static/style.css – Website styling.
- static/script.js – JavaScript functionality.
- expenses.db – SQLite database used to store expenses.
- requirements.txt – Required Python dependencies.
- README.md – Project documentation.

Project Limitations

The application does not include user registration, multiple user accounts, automatic bank connections, or currency conversion. These features were left out to keep the project simple and manageable within the available time.

Future Improvements

If I had another two weeks, I would add:

- Monthly expense reports.
- Charts showing expenses by category.
- Options to edit existing expenses.
- Monthly spending limits.
- Export expense records to CSV.

Project Development

The original proposal focused on creating a simple application to manage personal expenses. The final version maintained the original goals and included improvements to the visual design, automatic date selection, and expense management. I focused on making the main features work correctly instead of adding unnecessary complexity.

Credits and Resources

- CS50 – Course materials and programming concepts: https://cs50.harvard.edu/x/
- Python – https://docs.python.org/3/
- Flask – https://flask.palletsprojects.com/
- SQLite – https://www.sqlite.org/docs.html
- MDN Web Docs – https://developer.mozilla.org/
- ChatGPT – Assistance with Flask application structure, HTML, CSS, JavaScript, and debugging.

Screenshots

1. Main Dashboard – Total expenses of $280.00.

![Main Dashboard](Screenshot%202026-12-04%20214952.png)

2. Adding an Expense – Dinner added for $25.50, increasing the total to $305.50.

![Adding an Expense](Screenshot%202026-12-04%20215041.png)

3. Deleting an Expense – Gas expense of $45.00 removed, updating the total to $260.50.

![Deleting an Expense](Screenshot%202026-12-04%20215132.png)

GitHub Repository

https://github.com/GuilhermeSilvaBUC/IT145-Expense-Tracker
