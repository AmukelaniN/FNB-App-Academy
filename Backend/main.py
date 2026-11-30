import json

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, model_validator
from pwdlib import PasswordHash
from pathlib import Path



"""Foundation """
app = FastAPI(

    title="Household Budget & Expense App", # name dispayed on the API swagger
    description="Small JSON API to An application to manage household budgets and track expenses.",
    version="0.1.0" # current API version
)

""""My rooy endpint"""
@app.get("/")
def root() -> dict:
     """Landing page for the API."""
     return {
         "name": "Household Budget & Expense App",
         "docs" : "docs",
            "endpoints": [
            "/auth/register",
            "/auth/login",
            "/health",
            "/auth/logout",
            "/budget/summary",
            "/expenses",
             "/income"
        ]
        }

#checking if the API  still runs

@app.get("/health")
def health() -> dict:
    """check health of the API. returns ok if it is still running"""
    return {"status": "OK"}

# Our expenses
# When a user sends an expense to your API,
# FastAPI uses Pydantic to validate the incoming data.
class Expense (BaseModel):
    expense_id: str 
    name: str
    date: str
    amount: float
    description: str

# to get the store files 
DATA_FILE = Path(__file__).resolve().parent / "data" / "expense.json"

#save to json file
def save_expenses(expenses: list[dict]) -> None:
  DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

  DATA_FILE.write_text(
        json.dumps(expenses, indent=4),
        encoding="utf-8"
    )

# Reading expenses from my JSON file
def read_expenses() -> list[dict]:
    """checking if the datafile exits"""
    if not DATA_FILE.exists():
        return []
    file_content = DATA_FILE.read_text(encoding="utf-8")
    if not file_content.strip:
        return []
    return json.loads(file_content)

EXPENSES: list[dict] = read_expenses()


#creating get end point
@app.get("/expenses")
def get_expenses() -> list[dict]:
    return read_expenses()

#creating post end point
@app.post("/expenses")
def add_expense(expense: Expense):

    EXPENSES.append(expense.model_dump())

    save_expenses(EXPENSES)

    return {"message: " "Expense Has been added successfully"}


"""
Income management
Handing the creation and retrieval of income records.
Similar to expenses, we will create a Pydantic model for income and implement GET and POST endpoints.

"""

class Income(BaseModel):
    income_id: str
    description: str
    date: str
    amount: float


# to get the store files 
INCOME_FILE = Path(__file__).resolve().parent / "data" / "Income.json"

#saving to income json file

def save_income(income: list[dict]) -> None:
    # checking if the datafile exits and creates a directory in case it does not exist
    INCOME_FILE.parent.mkdir(parents=True, exist_ok=True)
    try:
        INCOME_FILE.write_text(
            json.dumps(income, indent=4),
            encoding="utf-8"
        )
    except OSError as ose:
        print("OSError: ", ose)

def read_income() -> list[dict]:
    if not INCOME_FILE.exists():
        return []

    read_content = INCOME_FILE.read_text(encoding="utf-8")
    if not read_content.strip():
        return []
    return json.loads(read_content)

INCOMES: list[dict] = read_income()

# Get Endpoint
@app.get("/income")
def get_income() -> list[dict]:
   return read_income()

# post End point

@app.post("/income")
def add_income(income : Income):
    try:
      incomes = read_income()
      incomes.append(income.model_dump())
      save_income(incomes)
      return {"message": "Income has been added successfully"}
    except FileNotFoundError as fnf:
        print("FnfError", fnf)

"""
Budget summary
Calculate the total income, total expenses, and the remaining balance.
"""
@app.get("/budget/summary")
def get_budget_sammary():
    try:
      #retrieve all expenses
      expenses = read_expenses()
      #get the income
      incomes = read_income()

      # calculating the total expenditure

      total_expenses = sum(
     expense["amount"] for expense in expenses
    )
       # Calculate total income
      total_income = sum(
        income["amount"] for income in incomes
    )

       # Calculate remaining balance
      remaining_balance = total_income - total_expenses
      return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "remaining_balance": remaining_balance
    }
    except FileNotFoundError as fnf:
     print("FileNotFoundError: ", fnf)

"""
Authentication
-Registration, login and logout.
"""
class UserRegister(BaseModel):
   username : str
   Email: EmailStr
   password : str
   confirm_password : str

   @model_validator(mode="after")

   def passwords_match(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")

        characters = "@!#$%^&*"

        if not any(char in characters for char in self.password):
            raise ValueError(
                "Password must contain at least one special character"
                )
        return self

USERS_FILE = Path(__file__).resolve().parent / "data" / "users.json"


def read_users() -> list[dict]:
    """Read registered users from the JSON data file."""
    if not USERS_FILE.exists():
        return []

    file_content = USERS_FILE.read_text(encoding="utf-8")
    if not file_content.strip():
        return []
    return json.loads(file_content)


password_hash = PasswordHash.recommended()

@app.post("/auth/register")

def register_user(user: UserRegister):

    users = read_users()

    try:
        # Check if the email already exists.
        for existing_user in users:
            if existing_user["Email"] == user.Email:
                return {"message": "Email already exists"}

        # Hash the password before storing it.
        hash_password = password_hash.hash(user.password)

        # Create a new user dictionary.
        new_user = {
            "username": user.username,
            "Email": user.Email,
            "password": hash_password,
        }
        users.append(new_user)
        USERS_FILE.parent.mkdir(parents=True, exist_ok=True)
        
        USERS_FILE.write_text(
            json.dumps(users, indent=4), 
            encoding="utf-8")
        
        return {"message": "User has been created successfully"}
    except Exception as e:
        return {"message": f"An error occurred: {str(e)}"}

    
"""
Login Function
"""
class UserLogin(BaseModel):
    Email: EmailStr
    password: str

#creating my end point
@app.post("/auth/login")
def Login(user: UserLogin):

    users = read_users()

    for user_in_json in users:

        if user_in_json["Email"] == str(user.Email):

            correct_password = password_hash.verify(
                user.password,
                user_in_json["password"]
            )

            if correct_password:
                return {
                    "message": "Successful",
                    "Username": user_in_json["username"]
                }

            raise HTTPException(
                status_code=401,
                detail="Invalid email or password"
            )

    raise HTTPException(
        status_code=401,
        detail="Invalid email or password"
    )