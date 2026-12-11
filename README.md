# FNB-App-Academy
## Household Budget & Expense App

A simple application of home budgeting that enables the user to register,
Log in and record income, track daily expenses. The dashboard helps
users can monitor their present balance and total expenses.

 Project purpose

The application has been designed to facilitate households in monitoring.
everyday spending, including expenses such as mobile data,
transportation, and groceries. It's designed to make common tasks easy to do.
quick.

## Features

-   User registration: Users are able to register.
- User login: Registered users will be able to log in to access the
    application.
-   Dashboard: Welcome message and recently visited sites are shown.
    expenses.
-   Add income: Users will be able to click Add Income to open a modal and add income to the account.
    enter income details.
-   Add Expense: This will launch a modal for a user to add an expense.
    Record an expense and
Expense overview: Allows viewing recent expenses and their dates.
    amounts.
Balance summary: Shows current balance and total
    expenditure.
	
## Technologies used

 Backend

-   Python
-   FastAPI
-   Uvicorn

 Frontend

-   Python
-   Flet
-   Requests (for communicating with the API)

 Project structure

The project can be broken down into two components:

-   Backend: The FastAPI application, started with Uvicorn.
-   Frontend: Flet desktop interface sends requests to
    the backend API.

 Getting started

 1. Requirements

Ensure that Python is installed in your computer.

If they are not already installed, install packages used by the project.
installed:

``` bash
pip install fastapi uvicorn flet requests
```

``` bash
pip install -r requirements.txt
```

 2. Run the backend

Open the terminal in the backend folder (the folder containing)
`main.py`) and run:

``` bash
python -m uvicorn main:app --reload
```

The API will normally be available at:

``` text
http://127.0.0.1:8000
```

By default the API documentation is interactive and can be found at:

``` text
http://127.0.0.1:8000/docs
```

Do not shut down this terminal as you use the frontend.

 3. Run the frontend

Open another terminal in the directory containing the file Flet
frontend's `main.py` file. Begin the front page with:

``` bash
python main.py
```

If you have some other Flet command with which you usually start your interface,
Use that command, instead.

Run both the backend and the frontend simultaneously, so the frontend can
Can communicate with the API.

## Using the application

1.  Open the application.
2.  Sign up for a user account.
3.  Go back to the log-in screen and log in with the account that you registered.
5. A welcome message is shown on the dashboard, followed by the recent expenses, the current transaction records and the total transaction value.
    Balance, and total expenses.
Select Add Income in the income modal and type in income.
    information.
7.  Click Add Expense, and then enter the expense amount.
    information.
8.  Check the dashboard to keep track of the expenses recorded and the balance.

 API connection

The Flet frontend uses HTTP to communicate with the FastAPI backend.
requests. The address for the backend in local development is:

``` text
http://127.0.0.1:8000
```

Ensure that the API URLs are correct on the frontend and match the address and routes.
Back-end set up.

 Design direction

The interface is simple, and the actions are clearly visible on the dashboard:

+   Green for adding income.
-   Green for increasing a product.
-   Tinted dyeing of current balance for green color.
-   Styling with a red tint (total expenditure).
A recent-expenses table that includes expense descriptions, dates and
    amounts.

