from .models import Expenses
from .storage import Storage
from datetime import date

class Service:

    def __init__(self,storage:Storage):
        self.storage=storage
    def add_expense(self,description, amount,expense_date: date):
        expenses=self.storage.load_expenses()
        new_id = max((e.id for e in expenses), default=0) + 1
        new_expense=Expenses(
            description=description,
            amount=amount,
            expense_date=expense_date,
            id=new_id

        )
        expenses.append(new_expense)
        self.storage.save_expenses(expenses=expenses)
        return new_expense 

    def get_expenses(self):
        return self.storage.load_expenses()
    
    def delete_expense(self, expense_id):
        expenses = self.storage.load_expenses()
        for expense in expenses:
            if expense.id == expense_id:
                expenses.remove(expense)
                self.storage.save_expenses(expenses)
                return True
        return False
    
    def get_total(self):
        return sum(e.amount for e in self.storage.load_expenses())

    def get_total_for_month(self, month, year):
        if month > 12 or month <= 0:
            raise ValueError("Month is incorrect")
        
        return sum(e.amount for e in self.storage.load_expenses() 
                   if e.date.month == month and e.date.year == year)

    def update_expense(self, expense_id, description, amount, expense_date):
        expenses=self.storage.load_expenses()
        for index,expense in enumerate(expenses):
            if expense.id == expense_id:
                expenses[index]= Expenses(expense_id, description, amount, expense_date)
                self.storage.save_expenses(expenses)
                return True
        return False
        
                