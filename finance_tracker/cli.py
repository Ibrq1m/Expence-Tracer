from .services import Service
from datetime import date

class ExpenseCli():

    def __init__(self, services: Service):
        self.services = services

    @staticmethod
    def show_menu():
        print("""
            Hi im a finance tracker.
            ===============================
                       Commands:
            -------------------------------
            1) help - show commands
            2) get_expenses - view all expenses
            3) update_exp - update an expense
            4) delete_exp - remove an expense
            5) add_exp - add an expense
            6) get_total - view sum of expenses
            7) get_total_for_month - view sum of expenses in a month
            8) quit - stop the proqram
            --------------------------------
            Write an command >> (command)
            ================================
              """)

    def run(self):
        commands = {
            "help": self.show_menu,
            "get_expenses": self.handle_list,
            "update_exp": self.handle_update,
            "delete_exp": self.handle_delete,
            "add_exp": self.handle__add,
            "get_total": self.handle_sum,
            "get_total_for_month": self.handle_sum_of_month
        }

        is_running = True
        while is_running:
            choice = input(">>").lower().strip()
            try:
                if choice in commands:
                    commands[choice]()
                elif choice == "quit":
                    is_running = False
                else:
                    print("Command is not exist")
            except ValueError as e:
                print(e)
            except Exception  as e:
                print(e)
    @staticmethod
    def ask_num(promt, cast=float):
        while True:
            try:
                value=cast(input(promt))
            except ValueError:
                print("Invalid number")
                continue
            if value<=0:
                print("Number must be possitive")
                continue
            return value

    @staticmethod
    def ask_date(prompt):
        while True:
            text = input(prompt).strip()
            if not text:
                return date.today()
            try:
                return date.fromisoformat(text)
            except ValueError:
                print("Use format YYYY-MM-DD")

    def handle__add(self):
        description=input("Deccription: ")
        amount=self.ask_num("Amount: ")
        expense_date=self.ask_date("Date (empty=today): ")
        expense=self.services.add_expense(description,amount,expense_date)
        print(f"Added {expense}")

    def handle_update(self):
        self.handle_list()
        expense_id=self.ask_num("ID: ", int)
        description=input("Deccription: ")
        amount=self.ask_num("Amount: ")
        expense_date=self.ask_date("Date (empty=today): ")
        expense=self.services.update_expense(expense_id, description,amount,expense_date)
        print(f"Updated {expense}")

    def handle_list(self):
        expenses=self.services.get_expenses()
        if not expenses:
            print("Not expenses yet")
        for expense in expenses:
            print (expense)

    def handle_sum(self):
        print(f"Total: {self.services.get_total():.2f}")

    def handle_sum_of_month(self):
        month=self.ask_num("Month: ", int )
        year=self.ask_num("Year: ", int)
        total=self.services.get_total_for_month(month,year)
        print(f"Total for moth: {total}")

    def handle_delete(self):
        expense_id=self.ask_num("ID: " ,int)
        expense=self.services.delete_expense(expense_id)
        print(f"Deleted {expense}")
