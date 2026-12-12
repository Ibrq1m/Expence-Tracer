from finance_tracker.cli import ExpenseCli
from finance_tracker.storage import Storage
from finance_tracker.services import Service

def main():
    storage_object=Storage(path="expenses.json")
    services_object=Service(storage_object)
    cli_object=ExpenseCli(services_object)
    cli_object.run()
if __name__== '__main__':
    main()