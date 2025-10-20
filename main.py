import csv

# Department class used to store data by department
class Department:
    name: str

    def __init__(self, name):
        self.name = name
        self.expenses = []

    # Returns total expenses for department
    def get_total_expenses(self):
        expenses = 0
        for expense in self.expenses:
            expenses += expense
        return expenses

    def add_expense(self, expense):
        self.expenses.append(expense)

    def get_name(self):
        return self.name

    def get_expenses(self):
        return self.expenses


departments = {}

with open("city-of-seattle-2012-expenditures-dollars.csv") as file:
    reader = csv.reader(file, delimiter=',')
    row_count = 1
    try:
        for row in reader:
            # Ignores header row and any row where there is no relevant data
            if row_count != 1 and row[3] != "":
                if row[0] not in departments:
                    # Adds new Department to departments dictionary if not already there
                    departments[row[0]] = Department(row[0])
                # Adds expense to relevant Department object
                departments[row[0]].add_expense(int(row[3]))
            row_count += 1

    # In case of extra blank lines at end of file
    except IndexError as e:
        pass

# Prints out total expenses for each department
for department in departments :
    print("Department: " + departments[department].get_name() + " spent $" + str(departments[department].get_total_expenses()) + ".00")


