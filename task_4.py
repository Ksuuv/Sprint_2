class EmployeeSalary:
    hourly_payment = 400
    def __init__(self, name, hours=None, rest_days=None, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email


    @classmethod
    def get_hours(cls, hours, rest_days):
        if hours is None:
            return (7 - rest_days) * 8
        else: return hours
        
    @classmethod
    def get_email(cls, name, email):
        if email is None:
            return f"{name}@email.com"
        else: return email
        
    @classmethod
    def set_hourly_payment(cls, new_payment):
        cls.hourly_payment = new_payment
    
    def salary(self):
        self.hours = self.get_hours(self.hours, self.rest_days)
        self.email = self.get_email(self.name, self.email)
        salary = self.hours * self.hourly_payment
        return salary


employee1 = EmployeeSalary(name="Мария", rest_days=0)
print(employee1.salary()) 