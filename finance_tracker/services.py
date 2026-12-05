from .models import Expenses
from .storage import Storage
from datetime import date

class Service:

    def __init__(self,storage:Storage):
        self.storage=storage
    def add(self,description, amount,date: date):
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