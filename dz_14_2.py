class Employee:
    company_name = 'TechCorp'

    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary

    def give_raise(self, percent):
        self.salary = self.salary + (self.salary * percent / 100)

    @classmethod
    def from_dict(cls, data):
        return cls(data['name'], data['position'], data['salary'])

    @staticmethod
    def calculate_tax(salary):
        return salary * 0.13


emp_data = {'name': 'Анна', 'position': 'Разработчик', 'salary': 3000}
emp = Employee.from_dict(emp_data)

print(emp.name, emp.position, emp.salary, emp.company_name)

emp.give_raise(10)
print('Новая зарплата:', emp.salary)

tax = Employee.calculate_tax(emp.salary)
print('Налог:', tax)
