import json
import os
from .models import Expenses



class Storage:
    def __init__(self,path):
         self.path=path 
   
    def load_expenses(self):
        if not os.path.exists(self.path):
            return []

        try:
            with open(self.path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except json.JSONDecodeError:
            return []

        expenses = []
        for item in data:
            expenses.append(Expenses.from_dict(item))
        return expenses


    def save_expenses(self,expenses):
            data=[]
            for expense in expenses:
                data.append(expense.to_dict())

            with open(self.path,"w",encoding="utf-8") as f:
                    json.dump(data,f,indent=4)
            
    