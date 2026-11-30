Personal Expense Tracker

IT145 – Introduction to Programming
Lesson 15 – Capstone Proposal and First Build
Student: Guilherme Pereira

Project Description

The Personal Expense Tracker is a web application that allows users to record, organize, and monitor their daily expenses.

Target Audience

This application is designed primarily for my personal use and for students who want a simple way to manage their spending without using spreadsheets, notebooks, or complicated financial applications.

Project Requirements

- Add expenses with a description, amount, category, and date.
- Display recorded expenses in an organized table.
- Automatically calculate total expenses.
- Allow users to delete expenses.
- Store expense information in a SQLite database.

Project Limitations

- No automatic bank account or credit card connections.
- No user registration or multiple user accounts.
- No automatic currency conversion.

Technologies Used

- Python – Application logic.
- Flask – Web framework and routes.
- SQLite – Database management.
- HTML – Website structure.
- CSS – Website design and responsive layout.
- JavaScript – Automatic date selection and deletion confirmation.
- GitHub – Source code storage and version control.

Expected Challenges

The most challenging part of this project is connecting Flask to SQLite and ensuring that expenses are correctly saved, displayed, and deleted. If I encounter difficulties, I will test each database operation separately and simplify the implementation when necessary.

First Build

The initial version includes a working Flask application, a styled dashboard, an expense form, SQLite integration, and automatic total calculations. The application also includes a delete function and JavaScript features.

First Obstacle

When I initially started the Flask application, the browser displayed an HTTP 502 error. I restarted the Flask server using the correct host and port configuration, and the application became accessible through GitHub Codespaces.

How to Run

1. Download or clone the repository.
2. Open the project folder in a terminal.
3. Install the required dependencies:

   pip install -r requirements.txt

4. Start the Flask application:

   python app.py

5. Open the application on port 5000.

The SQLite database is created automatically when the application starts.

Project Status

Lesson 15 first build completed. Further testing and improvements will be completed for the Lesson 16 final submission.

Author

Guilherme Pereira
IT145 – Introduction to Programming
2026
