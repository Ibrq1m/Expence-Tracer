from datetime import date

class Expenses:
    def __init__(self,id,description:str,amount:int,date:date):
        self.date=date
        self.description=description
        self.amount=amount
        self.id=id


    def to_dict(self):
        return {"id": self.id,
                "description": self.description,
                "amount": self.amount,
                "date": self.date.isoformat(),

        }
    @classmethod 
    def from_dict(cls,data):
         return cls(
             data["id"],
             data["description"],
             data["amount"],
             date.fromisoformat(data["date"])

         )
