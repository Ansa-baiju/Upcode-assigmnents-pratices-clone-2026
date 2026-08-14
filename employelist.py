# Parent Class
class Employee:
    def __init__(self, id, name, place, address, phone):
        self.id = id
        self.name = name
        self.place = place
        self.address = address
        self.phone = phone

    def display_employee(self):
        print(f"Employee ID: {self.id}\nName: {self.name}\nPlace: {self.place}\nAddress: {self.address}\nPhone: {self.phone}")


# Child Class - Permanent Employee
class PermanentEmployee(Employee):
    def __init__(self, id, name, place, address, phone, joining_date, designation, salary):
        super().__init__(id, name, place, address, phone)
        self.joining_date = joining_date
        self.designation = designation
        self.salary = salary

    def display_permanent(self):
        self.display_employee()
        print(f"Joining Date: {self.joining_date}\nDesignation: {self.designation}\nSalary: {self.salary}")


# Child Class - Contract Employee
class ContractEmployee(Employee):
    def __init__(self, id, name, place, address, phone, start_date, contract_end_date, hourly_rate):
        super().__init__(id, name, place, address, phone)
        self.start_date = start_date
        self.contract_end_date = contract_end_date
        self.hourly_rate = hourly_rate

    def display_contract(self):
        self.display_employee()
        print(f"Start Date: {self.start_date}\nContract End Date: {self.contract_end_date}\nHourly Rate: {self.hourly_rate}")


# User Input for Permanent Employee
print("Enter Permanent Employee Details")

id = input("Enter ID: ")
name = input("Enter Name: ")
place = input("Enter Place: ")
address = input("Enter Address: ")
phone = int(input("Enter Phone: "))
joining_date = input("Enter Joining Date: ")
designation = input("Enter Designation: ")
salary = input("Enter Salary: ")

permanent = PermanentEmployee(
    id, name, place, address, phone,
    joining_date, designation, salary
)


# User Input for Contract Employee
print("\nEnter Contract Employee Details")

id = input("Enter ID: ")
name = input("Enter Name: ")
place = input("Enter Place: ")
address = input("Enter Address: ")
phone = int(input("Enter Phone: "))
start_date = input("Enter Start Date: ")
contract_end_date = input("Enter Contract End Date: ")
hourly_rate = input("Enter Hourly Rate: ")

contract = ContractEmployee(
    id, name, place, address, phone,
    start_date, contract_end_date, hourly_rate
)

# Display Details
print("\nPermanent Employee Details")
permanent.display_permanent()

print("\nContract Employee Details")
contract.display_contract()