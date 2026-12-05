import json
import os
from .models import Expenses

""" состоит из двух частей
1- load  загружаем  и 2- save """


class Storage:
    def __init__(self,path):
         self.path=path 
    """У нас есть список словарей, полученный из JSON. Но мы хотим работать с объектами Expenses,
    поэтому обращаемся к классу и вызываем from_dict(), чтобы создать из каждого словаря отдельный объект."""
    def load_expenses(self):
        if not os.path.exists(self.path):
            return []

        with open(self.path, "r", encoding="utf-8") as f:
            data = json.load(f)

        expenses = []

        for item in data:
            expenses.append(Expenses.from_dict(item))

        return expenses


    """используем функцию to_dict() класса Expenses
        Для того что бы переобразовать каждый объект класса в словарь, для записи его  в виде json-файла"""
    def save_expenses(self,expenses):
            data=[]
            for expense in expenses:
                data.append(expense.to_dict())

            with open(self.path,"w",encoding="utf-8") as f:
                    json.dump(data,f,indent=4)
            
    """У нас уже есть список объектов Expenses. Мы проходим по нему циклом, берём каждый объект
        и преобразуем его в словарь через to_dict()."""