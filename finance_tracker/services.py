from .models import Expenses
from .storage import Storage
from datetime import date

class Service:

    def __init__(self,storage:Storage):
        self.storage=storage
    def add_expenses(self,description, amount,date: date):
        expenses=self.storage.load_expenses()
        if not expenses:
            new_id=0
        else:
            max_id=1
        for expense in expenses:
            if max_id<=expense.id:
                max_id=expense.id
        new_id=max_id + 1
        new_expense=Expenses(
            description=description,
            amount=amount,
            date=date,
            id=new_id

        )
        expenses.append(new_expense)
        self.storage.save_expenses(expenses=expenses)
        return new_expense 

    def view_expenses(self):
        expenses=self.storage.load_expenses()
        for expense in expenses:
            print(expense)

    def delete_expense(self):
        expenses = self.storage.load_expenses()
        self.view_expenses()

        try: 
            choose_id = int(input("Write an id for deleting an expense"))
            if choose_id <= 0:
                raise ValueError("Id must be positive NIGGER")
        except ValueError:
            print("Id must be a number")


        for expense in expenses:
            if expense["id"] == choose_id:
                expenses.remove(expense)
                print(f"Expense with id {expense["id"]} removed")
                break
        else:
            print(f"Expense with this id is not exist")


        self.storage.save_expenses(expenses=expenses)
        self.view_expenses()
    def sum_of_expenses(self):
        expenses=self.storage.load_expenses()
        sum=0
        for expense in expenses:
            sum+=expense["amount"]

        print(sum)

    def view_sum_of_expenses_month(self, month):
        if month > 12 or month <= 0:
            raise ValueError("Month is incorrect")
        
        expenses = self.storage.load_expenses()
        summary_of_expenses_month = 0
        for expense in expenses:
            if expense["date"].month == month:
                summary_of_expenses_month += expense["amount"]
        print(f"In {month} you spent {summary_of_expenses_month} $")