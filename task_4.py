class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, hours = None, rest_days = None, email = None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email
    
    @classmethod
    def get_hours(cls, name, hours = None, rest_days = None, email = None):
        if hours is None:
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def get_email(cls, name, hours = None, rest_days = None, email = None):
        if email is None:
            email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def set_hourly_payment(cls, new_paymet):
        cls.hourly_payment = new_paymet

    def salary(self):
        return self.hours * self.hourly_payment



employee1 = EmployeeSalary.get_hours("Василина", rest_days=3)
print(f"{employee1.name}, {employee1.hours}, {employee1.salary()}")  # 40 * 400 = 16000


employee2 = EmployeeSalary.get_email("Klim", hours=20)
print(f"{employee2.name}, {employee2.email}, {employee2.salary()}")


EmployeeSalary.set_hourly_payment(500)
employee3 = EmployeeSalary.get_hours("Регина", rest_days=3)
print(f"{employee3.name}, {employee3.hours}, {employee3.salary()}")  # 48 * 500 = 24000