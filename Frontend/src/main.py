import flet as ft
import requests
import random

EXPENSE_URL = "http://127.0.0.1:8000/expenses"
URL_SUMMARY = "http://127.0.0.1:8000/budget/summary"
URL_EXPENSE =  "http://127.0.0.1:8000/expenses"
LOGIN_URL =  "http://127.0.0.1:8000/auth/login"
REGISTER_URL = "http://127.0.0.1:8000/auth/register"
URL_INCOME = "http://127.0.0.1:8000/income"
def main(page: ft.Page):

    # Page configuration
    page.title = "Household Budget & Expense App"
    page.padding = 20
    page.vertical_alignment = ft.CrossAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window.width = 1000
    page.window.height = 750
    page.bgcolor = "#D3D3D3B9"

     #------------------------------------------------------------
        # REGISTER TEXTFIELDS
        #------------------------------------------------------------
    Fullname_Textfield = ft.TextField(
            label= "Full name",
            width= 350,
            hint_text= "Enter your full name",
            border_radius= 10,
            border_width= 2,
            border_color= "#000000",      
        )
    Register_Email_TextField = ft.TextField(
            label= "Enter your Email",
            width= 350,
            hint_text="Email",
            keyboard_type= ft.KeyboardType.EMAIL,
            border_radius= 10,
            border_width= 2,
            border_color= "#000000",
        )
    
    Register_password_textfield = ft.TextField(
            label= "Enter your Password",
            hint_text= "Password",
            border_radius= 10,
            border_color="#000000",
            border_width= 2,
            width= 350,
            can_reveal_password=True,
        )
    
    Register_confirm_password_textfield = ft.TextField(
            label= "Confirm Password",
            hint_text= "Confirm Password",
            border_radius= 10,
            border_color="#000000",
            border_width= 2,
            width= 350,
            can_reveal_password= True,
        )
        #-----------------------------------------------------
        # REGISTER
        #---------------------------------------------------
    Register_Error_Message = ft.Text("", color="red", size=14)

    sucessfull_login = ft.Text("", color="green", size=13)

    def Register():
        Register_Error_Message.value = ""
        # checking if the fields have values

        password = Register_password_textfield.value
        register_fullname = Fullname_Textfield.value.strip()
        confirm_password = Register_confirm_password_textfield.value
        Register_email = Register_Email_TextField.value.strip()

        if not password or not confirm_password or not Register_email or not register_fullname:
            Register_Error_Message.value = "One of the textfield is empty, please fill all fields"
            page.update()
            return
        # check if the passwords are the same
        if password != confirm_password:
          Register_Error_Message.value = "Passwords do not match"
          page.update()
          return
        

        register_data = {
            "username": register_fullname,
            "Email": Register_email,
            "password": password,
            "confirm_password": confirm_password,
        }

        try:
            response = requests.post(REGISTER_URL, json=register_data, timeout=10)
            response.raise_for_status()

            # close dialog after successful registration
            page.pop_dialog()

            # clear the text fields
            Register_Email_TextField.value = ""
            Fullname_Textfield.value = ""
            Register_confirm_password_textfield.value = ""
            Register_Email_TextField.value = ""

            sucessfull_login.value = "Registration successful! continue to login"
            page.update()

        except requests.exceptions.HTTPError:
            print("detail", "Registration failed.")

    # -----------------------------------------
    # a dialog for registration
    # -----------------------------------------
    dialog_register = ft.AlertDialog(
        modal=True,
        title=ft.Text(
            "Create an Account",
            size=25,
            color="#1E293B",
            weight=ft.FontWeight.BOLD,
        ),
        content=ft.Column(
            controls=[
                ft.Text("Register", size=13, color="grey"),
                Fullname_Textfield,
                Register_Email_TextField,
                Register_password_textfield,
                Register_confirm_password_textfield,
                Register_Error_Message,
            ],
            spacing=15,
            width=400,
        ),
        actions=[
            ft.Button(
                content=ft.Text("Cancel"),
                on_click=lambda e: page.pop_dialog(),
            ),
            ft.Button(
                content=ft.Text("Register", color="white"),
                bgcolor="#2563EB",
                on_click=Register,
            ),
        ],
        actions_alignment=ft.MainAxisAlignment.END,
    )

    # -------------------------------
    # function to open modal
    # -------------------------------
    def open_register_modal():
        Register_Error_Message.value = ""
        page.show_dialog(dialog_register)
    #--------------------------------------------------------
    # Fields for login
    #--------------------------------------------------------
       # email textfield
    email_textfield = ft.TextField(
        hint_text="Enter your Email",
        label="Email",
        keyboard_type=ft.KeyboardType.EMAIL,
        width=300,
        border_radius=10,
        border_color= "#000000",
        border_width=2,
    )

    password_text = ft.TextField(
        label="Password",
        hint_text="Enter your password",
        width=300,
        border_radius=10,
        border_color="#000000",
        border_width=2,
        password=True,
        can_reveal_password=True,
    )
    message = ft.Text(
            value="",
            color="red",
            size=13
        )
    message_email_password = ft.Text(
       "",color="red",size=14)
    email_password_error =ft.Text(
       "", color="red", size=14
    )
   #-------------------------------------------------------------
   # HANDLE LOGIN
   #-------------------------------------------------------------

    def click_login():

        password = password_text.value
        email = email_textfield.value

        message_email_password.value = ""
        if not password or not email:
            message_email_password.value = "Email or Password fields empty!!. Please Verify and try again"
            page.update()
            return
        
     

        Login_data = {
            "Email": email,
             "password": password
             
        }
        try:
            response = requests.post(
                LOGIN_URL,
                json=Login_data,
                timeout=10
            )

            if response.status_code == 401:
                email_password_error.value = "Incorrect email or password."
                page.update()
                return
            
            response.raise_for_status()
            
            login_results = response.json()
            user = login_results["Username"]
            print("Welcome", user )

            page.clean()
            page.add(view_dashboad(user))
            page.update()

        except requests.exceptions.ConnectionError:
            message_email_password.value = "Cannot connect to the server."
            page.update()

    
    
      
    btn_login = ft.Button(
       width= 150,
       content=ft.Text("Login", color="Black", weight=ft.FontWeight.BOLD),
       bgcolor="#2563EB",
        on_click=click_login


   )
    #---------------------------------------------------------------
    # LOGIN FORM
    #----------------------------------------------------------------
    form_login = ft.Container(
        content= ft.Column(
            controls=[
                ft.Text(
                    "Welcome",
                    size=20,
                    color= "#000000",
                    weight=ft.FontWeight.BOLD
                    
                ),
                
                  ft.Text(
                      "Please sign in to manage to household budget",
                       color = "black",
                       italic = True,
                       size=15,
                       text_align=ft.TextAlign.CENTER,
                       font_family="Roboto"
                  ),
                  ft.Divider(),
                  ft.Container(height = 20),
                   email_textfield,
                   password_text,
                    btn_login, 
                    email_password_error,
                    message_email_password,
                ft.Divider(),

                ft.Row(
                    controls=[
                        ft.Text("Don't have an account?"),
                        ft.TextButton(
                            content=ft.Text(
                            "Register",
                           color="#2563EB",
                          weight=ft.FontWeight.BOLD
                        ),
                        on_click= open_register_modal
                      )
                    ],
                    alignment=ft.MainAxisAlignment.CENTER
                )
            ],
             horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15
        ),
          width=430,
        padding=35,
        bgcolor="white",
        border_radius=10
     )
    #-----------------------------------------------------
    #
    #-----------------------------------------------------

    #------------------------------------------------------
    # Dashboard
    #------------------------------------------------------

    def view_dashboad(loggedin_user):
         page.bgcolor = "#F3F6FC"

         #============================
         # ADD EXPENSE TEXTFIELD
         #============================

         expense_name = ft.TextField(
             label= "Expense Name",
             width= 350,
             border_radius= 10,
             hint_text= "eg Airtime"
         )
         expense_date = ft.TextField(
               label="Date",
               width= 350,
               border_radius= 10,
               hint_text= "YYYY-MM-DD"        
                   )
         expense_amount = ft.TextField(
                label= "amount",
                width= 350,
                border_radius= 10,
                hint_text= "Enter amount"       
                  )
         expense_description = ft.TextField(
                label= "Description",
                width= 350,
                border_radius= 10,
                multiline= True,
                min_lines= 2,
                max_lines= 3,
                hint_text= "enter description(optional)"    
                  )

         error_expense = ft.Text("", color="red", size=13)

         def save_expense():
             error_expense.value = ""

             name = expense_name.value.strip() if expense_name.value else ""
             date = expense_date.value.strip() if expense_date.value else ""
             amount_text = expense_amount.value.strip() if expense_amount.value else ""
             description = expense_description.value.strip() if expense_description.value else ""

             if not name or not date or not amount_text:
                 error_expense.value = "Make sure all fields are complete"
                 page.update()
                 return

             try:
                 amount = float(amount_text)

                 if amount <= 0:
                     error_expense.value = "Amount cannot be less or equal to zero"
                     page.update()
                     return
             except ValueError:
                 error_expense.value = "Enter a valid amount"
                 page.update()
                 return

             data_expense = {
                "expense_id": str(random.randint(1000, 999999)),
                 "name": name,
                 "date": date,
                 "amount": amount,
                 "description": description,
             }

             try:
                 response = requests.post(URL_EXPENSE, json=data_expense)
                 response.raise_for_status()
                 page.pop_dialog()

                 # Loading dashboard with latest data
                 page.clean()
                 page.add(view_dashboad(loggedin_user))
                 page.update()

             except requests.exceptions.RequestException as httpe:
                 print("Error:", httpe)

                 if httpe.response is not None:
                     print("Status Code:", httpe.response.status_code)
                     print("Response:", httpe.response.text)
                     error_expense.value = f"Error: {httpe.response.text}"
                 else:
                     error_expense.value = "Cannot connect to the server."

                 page.update()

         #================
         # Expense Modal
         #================
         dialog_expense = ft.AlertDialog(
             modal=True,
             title=ft.Text(
                 "Add New Expense",
                 size=20,
                 color="blue",
                 weight=ft.FontWeight.BOLD,
             ),
             content=ft.Column(
                 controls=[
                     ft.Text("Enter your expense details"),
                     expense_name,
                     expense_date,
                     expense_amount,
                     expense_description,
                     error_expense,
                 ],
                 spacing=12,
                 width=300,
             ),
             actions=[
                 ft.TextButton(
                     content=ft.Text("Cancel"),
                     on_click=lambda e: page.pop_dialog(),
                 ),
                 ft.Button(
                     content=ft.Text("Save Expense", color="white"),
                     bgcolor="#2563EB",
                     on_click=save_expense,
                 ),
             ],
             actions_alignment=ft.MainAxisAlignment.END,
         )
         #===========================================
         #  Income Textfieldd
         #===========================================

         Income_description = ft.TextField(
             label= "Source of Income",
             width= 350,
             multiline=True,
             min_lines=2,
             max_lines=3,
             border_radius=10,
             hint_text= "e.g. Salary"
         )
         Income_Amount = ft.TextField(
            label= "Amount",
            width= 350,
            border_radius=10,
            hint_text= "Enter the amount"           
                 )  
         Income_date = ft.TextField(
             label= "Date",
              width= 350,
             border_radius=10,
             hint_text=  "YYYY-MM-DD"    
         )

         Income_error = ft.Text("", color="red", size=13)
             
         def save_income():
            Income_error.value = ""
            income_desc = Income_description.value.strip()
            date = Income_date.value.strip()
            amount_text = Income_Amount.value.strip()

            if not income_desc or not date or not amount_text:
                Income_error.value = "Please Make sure all fields are filled"
                page.update()
                return

            try:
                amount = float(amount_text)

                if amount <= 0:
                    Income_error.value = "Income amount must be greater than zero."
                    page.update()
                    return
            except (TypeError, ValueError):
                Income_error.value = "Income amount must be a valid number."
                page.update()
                return
            income_data = {
             "income_id": str(random.randint(1000, 999999)),
             "description": income_desc,
             "date": date,
             "amount": amount
            }
            try:
             response = requests.post(URL_INCOME,json=income_data)
             response.raise_for_status()
             print("Status:", response.status_code)
             page.pop_dialog()
             #clear the fields after closing the fields
             Income_Amount.value = ""
             Income_date.value =""
             Income_description.value =""

             #load the dashboard
             page.clean()
             page.add(view_dashboad(loggedin_user))
             page.update()

            except requests.exceptions.RequestException as error:
                print("Error",error )
                page.update()

         dialog_income = ft.AlertDialog(
             modal=True,
             title=ft.Text(
                 "Add New Income",
                 size=20,
                 color="#16A34A",
                 weight=ft.FontWeight.BOLD,
             ),
             content=ft.Column(
                 controls=[
                     ft.Text("Enter your income"),
                     Income_description,
                     Income_date,
                     Income_Amount,
                     Income_error,
                 ],
                 spacing=12,
                 width=300,
             ),
             actions=[
                 ft.TextButton(
                     content=ft.Text("Cancel"),
                     on_click=lambda e: page.pop_dialog(),
                 ),
                 ft.Button(
                     content=ft.Text("Save Income", color="white"),
                     bgcolor="#16A34A",
                     on_click=save_income,
                 ),
             ],
             actions_alignment=ft.MainAxisAlignment.END,
         )

              
    

         # Getting the expenses from the database
         row_expense = []
         try:
             response = requests.get(URL_EXPENSE)
             response.raise_for_status()
             results = response.json()
             print("message:", response.status_code)

             # Create a cell for every expense
             for expense in results:
                 row_expense.append(
                     ft.DataRow(
                         cells=[
                             ft.DataCell(ft.Text(expense["name"])),
                             ft.DataCell(ft.Text(expense["date"])),
                             ft.DataCell(ft.Text(f"R {expense['amount']:.2f}")),
                         ]
                     )
                 )
         except requests.exceptions.RequestException as error:
             print("Error loading expenses:", error)

         #----------------------------------------------------
         # Add income and expense button
         #----------------------------------------------------
         add_Income_button = ft.Button(
             content= ft.Text(
                 "+ Add Income",
                 size= 16,
                 color= "white",
                   weight=ft.FontWeight.BOLD,
                 
             ),
              width=190,
              height=40,
              bgcolor="#16A34A",
              color="white",
              on_click=lambda e: page.show_dialog(dialog_income)
             )


         add_Expense_button = ft.Button(
             content= ft.Text(
                 "+ Add Expense",
                 color= "white",
                 size= 16,
                 weight=ft.FontWeight.BOLD,

             ),
              width=190,
              height=40,
              bgcolor="#2563EB",
              color="white",
              on_click= lambda e: page.show_dialog(dialog_expense)
         )
         #------------------------------------------
         # Total balance and Total expenditure
         #------------------------------------------
          
         current_balance_total = 0.0
         total_expenditure = 0.0

         try:
             response_summary = requests.get(URL_SUMMARY)
             response_summary.raise_for_status()

             data_summary = response_summary.json()

             current_balance_total = float(data_summary["remaining_balance"]
              )
             total_expenditure = float(data_summary["total_expenses"])

         except requests.exceptions.RequestException as RE:
          print("Summary API Error:", RE) 

         #-------------------------------------
         # current balance box
         #-------------------------------------
         Current_balance = ft.Container(
              content=ft.Row(
                  controls=[
                      ft.Text(
                          "Current Balance:",
                          size=16,
                          weight=ft.FontWeight.BOLD,
                          color="#166534"
                      ),

                      ft.TextField(
                          value=f"R {current_balance_total:,.2f}",
                          read_only=True,
                          width=170,
                          text_align=ft.TextAlign.CENTER,
                          border_radius=10,
                          border_color="#16A34A"
                      )
                  ],
                  alignment=ft.MainAxisAlignment.SPACE_BETWEEN
              ),
              padding=15,
              bgcolor="#E8F5E9",
              border_radius=10,
              width=400
          )
         Total_expenditure = ft.Container(
              content=ft.Row(
                  controls=[
                      ft.Text(
                          "Total Expenditure:",
                          size=16,
                          weight=ft.FontWeight.BOLD,
                          color="#B91C1C"
                      ),

                      ft.TextField(
                          value=f"R {total_expenditure:,.2f}",
                          read_only=True,
                          width=170,
                          text_align=ft.TextAlign.CENTER,
                          border_radius=10,
                          border_color="#DC2626"
                      )
                  ],
                  alignment=ft.MainAxisAlignment.SPACE_BETWEEN
              ),
              padding=15,
              bgcolor="#FFEBEE",
              border_radius=10,
              width=400
          )
             #------------------------------------------------------
             # Table for the expense( expense name, data and amount)
             #-------------------------------------------------------
             
         table_expense = ft.DataTable(
                columns=[
                   ft.DataColumn(
                      ft.Text(
                         "EXPENSE",
                         weight=ft.FontWeight.BOLD,
                          color = "#334155",
                          size=14
                      )
                   ),
                   ft.DataColumn(
                      ft.Text(
                         "DATE",
                         weight=ft.FontWeight.BOLD,
                         color = "#334155",
                         size=14,

                      )
                   ),
                   ft.DataColumn(
         
                      ft.Text(
                         "AMOUNT",
                         weight=ft.FontWeight.BOLD,
                         color = "#334155",
                         size=14
                      )
                   ),
         
                ],
                       rows=row_expense,
                       data_row_min_height=80,
                       heading_row_height=80,
                       horizontal_lines=ft.BorderSide(2,"#E2E8F0"),
                       vertical_lines= ft.BorderSide(2,"#E2E8F0"),
                       heading_row_color= {
                          ft.ControlState.HOVERED: "#EFF6FF",
                          ft.ControlState.DEFAULT: "#FFFFFF",
                       },
                       border=ft.Border.all(3, "#E2E8F0"),
                       border_radius=15,
                       data_row_color= "white",
                       column_spacing=80,
                       min_width=800,
                     
                     

             )
         
        # 4. Return the dashboard
         return ft.Container(
           
            content=ft.Column(
            controls=[ 
                 ft.Text(
                          f"Welcome back, {loggedin_user}!",
                           size=28,
                           italic = True,
                           weight=ft.FontWeight.BOLD,
                           color="#1E293B"
                             ),

                             ft.Divider(),  

                             ft.Row(
                             controls=[
                             add_Income_button,
                             add_Expense_button
                              ],
                              alignment=ft.MainAxisAlignment.CENTER,
                             spacing=30
                             ),                            
                ft.Text("Recent Expenses",
                        size=20,
                         weight=ft.FontWeight.BOLD,
                         color = "black"
                        ),
         
                table_expense,
                ft.Container(height=20),
                ft.Row(
                     controls=[
                         Current_balance,
                         Total_expenditure
                     ],
                     alignment=ft.MainAxisAlignment.CENTER,
                     spacing=20,
                     wrap=True
                 ),
                 ft.Container(height=20),
            ],
             horizontal_alignment=ft.CrossAxisAlignment.CENTER,
             spacing=15,
             alignment=ft.MainAxisAlignment.START,
        ),
        bgcolor= "white",
        border_radius=10,
       
        
        
        
    )
    
    #--------------------------------
    # Handle route change
    # ----------------------------   
    def route_change():

     page.views.clear()

     if page.route == "/":
        page.views.append(
            ft.View(
                "/",
                controls=[form_login],
                vertical_alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            )
        )

     elif page.route == "/dashboard":
        page.views.append(view_dashboad())

        page.update()


        page.on_route_change = route_change
        page.go("/")  
        #-------------------------------------------

    page.add(form_login)
if __name__ == "__main__":
    ft.run(main)