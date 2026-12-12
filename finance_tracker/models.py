from datetime import date


class Expenses:
    def __init__(self, id: int, description: str, amount: float, expense_date: date):
        if not description.strip():
            raise ValueError("Description must not be empty")
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.id = id
        self.description = description
        self.amount = amount
        self.date = expense_date

    def __str__(self):
        return f"[{self.id}] {self.date} | {self.description} | {self.amount:.2f}"

    def to_dict(self):
        return {
            "id": self.id,
            "description": self.description,
            "amount": self.amount,
            "date": self.date.isoformat(),
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id"],
            data["description"],
            data["amount"],
            date.fromisoformat(data["date"]),
        )
