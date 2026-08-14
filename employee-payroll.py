import csv
import os
FILE_NAME = "employees.csv"
class Employee:
  """Represent an employee and calculate their salary."""
  
  def __init__(
    self,
    employee_id,
    name,
    department,
    designation,
    basic_salary
  ):
    """Initialize employee details."""
    self.employee_id = employee_id
    self.name = name
    self.department = department
    self.designation = designation
    self.basic_salary = basic_salary
    
  def calculate_allowance(self):
    """Calculate 20 percent of the basic salary as allowance."""
    return self.basic_salary * 0.20
    
  def calculate_tax(self):
    """Calculate 10 percent of the gross salary as tax."""
    gross_salary = (
      self.basic_salary + self.calculate_allowance()
    )
    tax = gross_salary * 0.10
    return tax
    
  def calculate_net_salary(self):
    """Calculate the employee's net salary."""
    gross_salary = (
      self.basic_salary + self.calculate_allowance()
    )
    tax = self.calculate_tax()
    return gross_salary - tax
    
  def display(self):
    """Display employee information."""
    allowance = self.calculate_allowance()
    tax = self.calculate_tax()
    net_salary = self.calculate_net_salary()
    
    print(f"Employee ID: {self.employee_id}")
    print(f"Name: {self.name}")
    print(f"Department: {self.department}")
    print(f"Designation: {self.designation}")
    print(f"Basic Salary: {self.basic_salary:.2f}")
    print(f"Allowance: {allowance:.2f}")
    print(f"Tax: {tax:.2f}")
    print(f"Net Salary: {net_salary:.2f}")
    print("-" *40)

class PayrollSystem:
  """Manage employees and payroll operations."""
  
  def __init__(self):
    """Initialize the payroll system."""
    self.employees = []
    self.load_employees()
    
  def create_file(self):
    """Create the employee CSV file if it does not exist."""
    if not os.path.exists(FILE_NAME):
      with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(
          [
            "Employee ID",
            "Name",
            "Department",
            "Designation",
            "Basic Salary"
          ]
        )
        
  def load_employees(self):
    """Load employee records from the CSV file."""
    self.create_file()
    
    try:
      with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        
        for row in reader:
          employee = Employee(
            row["Employee ID"],
            row["Name"],
            row["Department"],
            row["Designation"],
            float(row["Basic Salary"])
          )
          
          self.employees.append(employee)
          
    except(ValueError, KeyError):
      print("Error loading employee records.")
      
  def save_employees(self):
    """Savve all employee records to the CSV file."""
    with open(FILE_NAME, "w", newline="") as file:
      writer = csv.writer(file)
      writer.writerow(
        [
          "Employee ID",
          "Name",
          "Department",
          "Designation",
          "Basic Salary"
        ]
      )
      
      for employee in self.employees:
        writer.writerow(
          [
            employee.employee_id,
            employee.name,
            employee.department,
            employee.designation,
            employee.basic_salary
          ]
        )
        
  def find_employee(self, employee_id):
    """Find an employee by their ID."""
    for employee in self.employees:
      if employee.employee_id == employee_id:
        return employee
        
    return None
    
  def add_employee(self):
    """Add a new employee to the payroll system."""
    employee_id = input("Enter employee ID: ").strip()
    
    if self.find_employee(employee_id):
      print("An employee with this ID already exists.")
      return
      
    name = input("Enter employee name: ").strip()
    department = input("Enter department: ").strip()
    designation = input("Enter designation: ").strip()
    
    if not name or not department or not designation:
      print("Employee details cannot be empty.")
      return
      
    try:
      basic_salary = float(input("Enter basic salary: "))
      
      if basic_salary <=0:
        print("Salary must be greater than zero.")
        return
        
    except ValueError:
      print("Invalid salary. Please enter a number.")
      return
      
    employee = Employee(
      employee_id,
      name,
      department,
      designation,
      basic_salary
    )
    
    self.employees.append(employee)
    self.save_employees()
    
    print("Employee added successfully.")
    
  def view_employees(self):
    """Display all employee records."""
    if not self.employees:
      print("No employee records found.")
      return
      
    print("\n=== Employee Records ===")
    for employee in self.employees:
      employee.display()
      
  def search_employee(self):
    """Search for an employee by ID or name."""
    search_value = input(
      "Enter employee ID or name: "
    ).strip().lower()
    
    found = False
    
    for employee in self.employees:
      if(
        employee.employee_id.lower() == search_value
        or employee.name.lower() == search_value
      ):
        employee.display()
        found = True
        
    if not found:
      print("Employee not found.")
      
  def update_employee(self):
    """Update an existing employee's details."""
    employee_id = input("Enter employee ID to update: ").strip()
    employee = self.find_employee(employee_id)
    
    if employee is None:
      print("Employee not found.")
      return
      
    print("Press Enter to keep the existing value.")
    name = input(f"Name ({employee.name}): ").strip()
    department = input(
      f"Department ({employee.department}): "
    ).strip()
    designation = input(
      f"Designation ({employee.designation}): "
    ).strip()
    salary = input(
      f"Basic Salary ({employee.basic_salary}): "
    ).strip()
    
    if name:
      employee.name = name
      
    if department:
      employee.department = department
      
    if designation:
      employee.designation = designation
      
    if salary:
      try:
        new_salary = float(salary)
        
        if new_salary <=0:
          print("Salary must be greater than zero.")
          return
          
        employee.basic_salary = new_salary
        
      except ValueError:
        print("Invalid salary.")
        return
        
    self.save_employees()
    print("Employee updated successfully.")
    
  def delete_employee(self):
    """Delete an employee from the payroll system."""
    employee_id = input("Enter employee ID to delete: ").strip()
    employee = self.find_employee(employee_id)
    
    if employee is None:
      print("Employee not found.")
      return
      
    self.employees.remove(employee)
    self.save_employees()
    
    print("Employee deleted successfullt.")
    
  def generate_salary_slip(self):
    """Generate a salary slip for an employee."""
    employee_id = input("Enter employee ID: ").strip()
    employee = self.find_employee(employee_id)
    
    if employee is None:
      print("Employee not found.")
      return
      
    allowance = employee.calculate_allowance()
    tax = employee.calculate_tax()
    net_salary = employee.calculate_net_salary()
    
    print("\n========== SALARY SLIP ==========")
    print(f"Employee ID: {employee.employee_id}")
    print(f"Name: {employee.name}")
    print(f"Department: {employee.department}")
    print(f"Designation: {employee.designation}")
    print("----------------------------------")
    print(f"Basic Salary: {employee.basic_salary:.2f}")
    print(f"Allowance: {allowance:.2f}")
    print(f"Tax: {tax:.2f}")
    print(f"Net Salary: {net_salary:.2f}")
    print("==================================")
    
  def payroll_summary(self):
    """Display a summary of the payroll."""
    if not self.employees:
      print("No employee records found.")
      return
      
    total_basic_salary = sum(
      employee.basic_salary
      for employee in self.employees
    )
    
    total_net_salary = sum(
      employee.calculate_net_salary()
      for employee in self.employees
    )
    
    average_salary = total_basic_salary / len(self.employees)
    
    departments = {
      employee.department
      for employee in self.employees
    }
    print("\n========== PAYROLL SUMMARY ==========")
    print(f"Total Employees: {len(self.employees)}")
    print(f"Total Basic Salary: {total_basic_salary:.2f}")
    print(f"Total Net Salary: {total_net_salary:.2f}")
    print(f"Average Basic Salary: {average_salary:.2f}")
    print(f"Departments:{', '.join(sorted(departments))}")
    print("===========================================")
    
  def run(self):
    """Run the main payroll system menu."""
    while True:
      print("\n=== Employee Payroll System ===")
      print("1. Add Employee")
      print("2. View All Employees")
      print("3. Search Employee")
      print("4. Update Employee")
      print("5. Delete Employee")
      print("6. Generate Salary Slip")
      print("7. Payroll Summary")
      print("8. Exit")
      
      choice = input("Enter your choice: ").strip()
      
      if choice == "1":
        self.add_employee()
      
      elif choice == "2":
        self.view_employees()
        
      elif choice == "3":
        self.search_employee()
        
      elif choice == "4":
        self.update_employee()
        
      elif choice == "5":
        self.delete_employee()
        
      elif choice == "6":
        self.generate_salary_slip()
        
      elif choice == "7":
        self.payroll_summary()
        
      elif choice == "8":
        print("Thank you for using the Payroll System!")
        break
        
      else:
        print("Invalid choice. Please select 1-8.")

def main():
  """Start the Employee Payroll System."""
  payroll_system = PayrollSystem()
  payroll_system.run()

if __name__ == "__main__":
  main()

""" Output:
=== Employee Payroll System ===
1. Add Employee
2. View All Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Generate Salary Slip
7. Payroll Summary
8. Exit
Enter your choice: 2
No employee records found.

=== Employee Payroll System ===
1. Add Employee
2. View All Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Generate Salary Slip
7. Payroll Summary
8. Exit
Enter your choice: 1
Enter employee ID: 343
Enter employee name: Poorvi Goyal
Enter department: IT
Enter designation: Vice President
Enter basic salary: 300000
Employee added successfully.

=== Employee Payroll System ===
1. Add Employee
2. View All Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Generate Salary Slip
7. Payroll Summary
8. Exit
Enter your choice: 1
Enter employee ID: 342
Enter employee name: XYZ
Enter department: Sales
Enter designation: Senior Manager
Enter basic salary: 100000
Employee added successfully.

=== Employee Payroll System ===
1. Add Employee
2. View All Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Generate Salary Slip
7. Payroll Summary
8. Exit
Enter your choice: 1
Enter employee ID: 356
Enter employee name: Amit Goyal
Enter department: President
Enter designation: President
Enter basic salary: 400000
Employee added successfully.

=== Employee Payroll System ===
1. Add Employee
2. View All Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Generate Salary Slip
7. Payroll Summary
8. Exit
Enter your choice: 2

=== Employee Records ===
Employee ID: 343
Name: Poorvi Goyal
Department: IT
Designation: Vice President
Basic Salary: 300000.00
Allowance: 60000.00
Tax: 36000.00
Net Salary: 324000.00
----------------------------------------
Employee ID: 342
Name: XYZ
Department: Sales
Designation: Senior Manager
Basic Salary: 100000.00
Allowance: 20000.00
Tax: 12000.00
Net Salary: 108000.00
----------------------------------------
Employee ID: 356
Name: Amit Goyal
Department: President
Designation: President
Basic Salary: 400000.00
Allowance: 80000.00
Tax: 48000.00
Net Salary: 432000.00
----------------------------------------

=== Employee Payroll System ===
1. Add Employee
2. View All Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Generate Salary Slip
7. Payroll Summary
8. Exit
Enter your choice: 3
Enter employee ID or name: 343
Employee ID: 343
Name: Poorvi Goyal
Department: IT
Designation: Vice President
Basic Salary: 300000.00
Allowance: 60000.00
Tax: 36000.00
Net Salary: 324000.00
----------------------------------------

=== Employee Payroll System ===
1. Add Employee
2. View All Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Generate Salary Slip
7. Payroll Summary
8. Exit
Enter your choice: 4
Enter employee ID to update: 356
Press Enter to keep the existing value.
Name (Amit Goyal): 
Department (President): HR
Designation (President): 
Basic Salary (400000.0):
Employee updated successfully.

=== Employee Payroll System ===
1. Add Employee
2. View All Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Generate Salary Slip
7. Payroll Summary
8. Exit
Enter your choice: 5
Enter employee ID to delete: 342
Employee deleted successfullt.

=== Employee Payroll System ===
1. Add Employee
2. View All Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Generate Salary Slip
7. Payroll Summary
8. Exit
Enter your choice: 6
Enter employee ID: 343

========== SALARY SLIP ==========
Employee ID: 343
Name: Poorvi Goyal
Department: IT
Designation: Vice President
----------------------------------
Basic Salary: 300000.00
Allowance: 60000.00
Tax: 36000.00
Net Salary: 324000.00
==================================

=== Employee Payroll System ===
1. Add Employee
2. View All Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Generate Salary Slip
7. Payroll Summary
8. Exit
Enter your choice: 7

========== PAYROLL SUMMARY ==========
Total Employees: 2
Total Basic Salary: 700000.00
Total Net Salary: 756000.00
Average Basic Salary: 350000.00
Departments:HR, IT
===========================================

=== Employee Payroll System ===
1. Add Employee
2. View All Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Generate Salary Slip
7. Payroll Summary
8. Exit
Enter your choice: 8
Thank you for using the Payroll System!
"""


        
        
      
    
