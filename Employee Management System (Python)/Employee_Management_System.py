import abc
import json
import os
from abc import ABC, abstractmethod


# CLASS 1: Employee (Abstract Base Class)
class Employee(ABC):
    """Abstract base class for employees"""

    def __init__(self, employee_id, name, department):
        self._employee_id = employee_id
        self._name = name
        self._department = department

    @property
    def employee_id(self):
        """Read-only employee ID"""
        return self._employee_id

    @property
    def name(self):
        """Read-only employee name"""
        return self._name

    @property
    def department(self):
        """Read/write department"""
        return self._department

    @department.setter
    def department(self, value):
        self._department = value

    @abstractmethod
    def calculate_salary(self):
        """Calculate employee salary"""
        pass

    def display_details(self):
        """Display basic employee details"""
        return f"ID: {self._employee_id}, Name: {self._name}, Dept: {self._department}"

    def to_dict(self):
        """Convert employee to dictionary"""
        return {
            'employee_id': self._employee_id,
            'name': self._name,
            'department': self._department,
            'type': 'employee'
        }

    def __str__(self):
        return self.display_details()

    def __repr__(self):
        return f"Employee({self._employee_id}, {self._name})"


# CLASS 2: FullTimeEmployee
class FullTimeEmployee(Employee):
    """Full-time employee with monthly salary"""

    def __init__(self, employee_id, name, department, monthly_salary):
        super().__init__(employee_id, name, department)
        self._monthly_salary = monthly_salary

    @property
    def monthly_salary(self):
        """Read/write monthly salary"""
        return self._monthly_salary

    @monthly_salary.setter
    def monthly_salary(self, value):
        if value < 0:
            raise ValueError("Monthly salary cannot be negative")
        self._monthly_salary = value

    def calculate_salary(self):
        """Calculate monthly salary"""
        return self._monthly_salary

    def display_details(self):
        """Display full-time employee details"""
        return f"{super().display_details()}, Monthly Salary: {self._monthly_salary}"

    def to_dict(self):
        """Convert to dictionary"""
        data = super().to_dict()
        data['monthly_salary'] = self._monthly_salary
        data['type'] = 'fulltime'
        return data


# CLASS 3: PartTimeEmployee
class PartTimeEmployee(Employee):
    """Part-time employee with hourly rate"""

    def __init__(self, employee_id, name, department, hourly_rate, hours_worked_per_month):
        super().__init__(employee_id, name, department)
        self._hourly_rate = hourly_rate
        self._hours_worked_per_month = hours_worked_per_month

    @property
    def hourly_rate(self):
        """Read/write hourly rate"""
        return self._hourly_rate

    @hourly_rate.setter
    def hourly_rate(self, value):
        if value < 0:
            raise ValueError("Hourly rate cannot be negative")
        self._hourly_rate = value

    @property
    def hours_worked_per_month(self):
        """Read/write hours worked per month"""
        return self._hours_worked_per_month

    @hours_worked_per_month.setter
    def hours_worked_per_month(self, value):
        if value < 0:
            raise ValueError("Hours worked cannot be negative")
        self._hours_worked_per_month = value

    def calculate_salary(self):
        """Calculate monthly salary from hourly rate"""
        return self._hourly_rate * self._hours_worked_per_month

    def display_details(self):
        """Display part-time employee details"""
        return f"{super().display_details()}, Hourly Rate: {self._hourly_rate}, Hours/Month: {self._hours_worked_per_month}"

    def to_dict(self):
        """Convert to dictionary"""
        data = super().to_dict()
        data['hourly_rate'] = self._hourly_rate
        data['hours_worked_per_month'] = self._hours_worked_per_month
        data['type'] = 'parttime'
        return data


# CLASS 4: Manager
class Manager(FullTimeEmployee):
    """Manager with bonus"""

    def __init__(self, employee_id, name, department, monthly_salary, bonus):
        super().__init__(employee_id, name, department, monthly_salary)
        self._bonus = bonus

    @property
    def bonus(self):
        """Read/write bonus"""
        return self._bonus

    @bonus.setter
    def bonus(self, value):
        if value < 0:
            raise ValueError("Bonus cannot be negative")
        self._bonus = value

    def calculate_salary(self):
        """Calculate salary with bonus"""
        return super().calculate_salary() + self._bonus

    def display_details(self):
        """Display manager details"""
        return f"{super().display_details()}, Bonus: {self._bonus}"

    def to_dict(self):
        """Convert to dictionary"""
        data = super().to_dict()
        data['bonus'] = self._bonus
        data['type'] = 'manager'
        return data


# CLASS 5: Company
class Company:
    """Company class to manage employees"""

    def __init__(self, data_file='employees.json'):
        self._employees = {}
        self._data_file = data_file
        self._load_data()

    def _load_data(self):
        """Load employees from JSON file"""
        if not os.path.exists(self._data_file):
            return

        try:
            with open(self._data_file, 'r') as f:
                data = json.load(f)
                for emp_data in data:
                    emp_type = emp_data.get('type')

                    if emp_type == 'fulltime':
                        emp = FullTimeEmployee(
                            emp_data['employee_id'],
                            emp_data['name'],
                            emp_data['department'],
                            emp_data['monthly_salary']
                        )
                    elif emp_type == 'parttime':
                        emp = PartTimeEmployee(
                            emp_data['employee_id'],
                            emp_data['name'],
                            emp_data['department'],
                            emp_data['hourly_rate'],
                            emp_data['hours_worked_per_month']
                        )
                    elif emp_type == 'manager':
                        emp = Manager(
                            emp_data['employee_id'],
                            emp_data['name'],
                            emp_data['department'],
                            emp_data['monthly_salary'],
                            emp_data['bonus']
                        )
                    else:
                        continue

                    self._employees[emp.employee_id] = emp
        except FileNotFoundError:
            pass
        except Exception as e:
            print(f"Error loading data: {e}")

    def _save_data(self):
        """Save employees to JSON file"""
        try:
            data = [emp.to_dict() for emp in self._employees.values()]
            with open(self._data_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving data: {e}")

    def add_employee(self, employee):
        """Add employee to company"""
        if employee.employee_id in self._employees:
            return False
        self._employees[employee.employee_id] = employee
        self._save_data()
        return True

    def remove_employee(self, employee_id):
        """Remove employee from company"""
        if employee_id not in self._employees:
            return False
        del self._employees[employee_id]
        self._save_data()
        return True

    def find_employee(self, employee_id):
        """Find employee by ID"""
        return self._employees.get(employee_id)

    def search_by_name(self, name):
        """Search employees by name (case-insensitive)"""
        search_name = name.lower()
        return [emp for emp in self._employees.values()
                if search_name in emp.name.lower()]

    def calculate_total_payroll(self):
        """Calculate total payroll"""
        return sum(emp.calculate_salary() for emp in self._employees.values())

    def display_all_employees(self):
        """Display all employees"""
        if not self._employees:
            print("No employees found.")
            return

        for emp in self._employees.values():
            print(emp.display_details())

    def generate_payroll_report(self):
        """Generate payroll report"""
        if not self._employees:
            print("No employees found.")
            return

        print("\n" + "="*60)
        print(f"{'ID':<12} {'Name':<20} {'Type':<15} {'Salary':<12}")
        print("="*60)

        for emp in self._employees.values():
            emp_type = type(emp).__name__
            salary = emp.calculate_salary()
            print(f"{emp.employee_id:<12} {emp.name:<20} {emp_type:<15} ${salary:>10.2f}")

        print("="*60)
        total = self.calculate_total_payroll()
        print(f"{'TOTAL PAYROLL':<47} ${total:>10.2f}")
        print("="*60 + "\n")


# MAIN CONSOLE INTERFACE
def main():
    """Main console interface"""
    company = Company()

    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. Remove Employee")
        print("3. Display All Employees")
        print("4. Search Employee (by ID or Name)")
        print("5. Calculate Total Payroll")
        print("6. Generate Payroll Report")
        print("7. Exit")
        print("="*40)

        choice = input("Enter your choice (1-7): ").strip()

        if choice == '1':
            # Add Employee
            try:
                print("\nSelect Employee Type:")
                print("1. Full-Time")
                print("2. Part-Time")
                print("3. Manager")
                emp_type = input("Enter type (1-3): ").strip()

                emp_id = input("Enter Employee ID: ").strip()
                name = input("Enter Name: ").strip()
                department = input("Enter Department: ").strip()

                if emp_type == '1':
                    salary = float(input("Enter Monthly Salary: "))
                    if salary < 0:
                        raise ValueError("Salary cannot be negative")
                    emp = FullTimeEmployee(emp_id, name, department, salary)

                elif emp_type == '2':
                    hourly_rate = float(input("Enter Hourly Rate: "))
                    hours = float(input("Enter Hours per Month: "))
                    if hourly_rate < 0 or hours < 0:
                        raise ValueError("Values cannot be negative")
                    emp = PartTimeEmployee(emp_id, name, department, hourly_rate, hours)

                elif emp_type == '3':
                    salary = float(input("Enter Monthly Salary: "))
                    bonus = float(input("Enter Bonus: "))
                    if salary < 0 or bonus < 0:
                        raise ValueError("Values cannot be negative")
                    emp = Manager(emp_id, name, department, salary, bonus)

                else:
                    print("Invalid employee type!")
                    continue

                if company.add_employee(emp):
                    print(f"✓ Employee {name} added successfully!")
                else:
                    print(f"✗ Employee ID {emp_id} already exists!")

            except ValueError as e:
                print(f"✗ Error: {e}")
            except Exception as e:
                print(f"✗ Invalid input: {e}")

        elif choice == '2':
            # Remove Employee
            emp_id = input("Enter Employee ID to remove: ").strip()
            if company.remove_employee(emp_id):
                print(f"✓ Employee {emp_id} removed successfully!")
            else:
                print(f"✗ Employee {emp_id} not found!")

        elif choice == '3':
            # Display All Employees
            print("\n" + "-"*60)
            company.display_all_employees()
            print("-"*60)

        elif choice == '4':
            # Search Employee
            search_type = input("Search by (1) ID or (2) Name? Enter 1 or 2: ").strip()

            if search_type == '1':
                emp_id = input("Enter Employee ID: ").strip()
                emp = company.find_employee(emp_id)
                if emp:
                    print(f"\n{emp.display_details()}")
                else:
                    print(f"✗ Employee {emp_id} not found!")

            elif search_type == '2':
                name = input("Enter Name (or part of name): ").strip()
                results = company.search_by_name(name)
                if results:
                    print(f"\nFound {len(results)} employee(s):")
                    for emp in results:
                        print(f"  {emp.display_details()}")
                else:
                    print(f"✗ No employees found with name containing '{name}'")

            else:
                print("Invalid search type!")

        elif choice == '5':
            # Calculate Total Payroll
            total = company.calculate_total_payroll()
            print(f"\nTotal Monthly Payroll: ${total:,.2f}")

        elif choice == '6':
            # Generate Payroll Report
            company.generate_payroll_report()

        elif choice == '7':
            # Exit
            print("\nGoodbye!")
            break

        else:
            print("✗ Invalid choice! Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
