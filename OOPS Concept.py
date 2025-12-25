
-------------------Bank Account Management----------------------

class BankAccount:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance: {self.__balance}")
        else:
            print("Insufficient balance or invalid amount.")

    def get_balance(self):
        return self.__balance

class SavingsAccount(BankAccount):
    def __init__(self, account_number, balance=0, interest_rate=0.05):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        interest = self.get_balance() * self.interest_rate
        print(f"Interest earned: {interest}")
        return interest



class CurrentAccount(BankAccount):
    def __init__(self, account_number, balance=0, minimum_balance=1000):
        super().__init__(account_number, balance)
        self.minimum_balance = minimum_balance

    def withdraw(self, amount):
        if amount > 0 and (self.get_balance() - amount) >= self.minimum_balance:
            # call parent withdraw
            super().withdraw(amount)
        else:
            print("Withdrawal denied. Minimum balance requirement not met.")

-----------------Employee Management----------------------

class Employee:
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary
    class RegularEmployee(Employee): def

    __init__(self, name, base_salary, bonus): super().__init__(name, base_salary)
    self.bonus = bonus

    def calculate_salary(self): return self.base_salary + self.bonus

    class ContractEmployee(Employee):
        def __init__(self, name, hourly_rate, hours_worked):
            super().__init__(name, 0)
            self.hourly_rate = hourly_rate
            self.hours_worked = hours_worked

        def calculate_salary(self):
            return self.hourly_rate * self.hours_worked

        class Manager(Employee):
            def __init__(self, name, base_salary, incentive):
                super().__init__(name, base_salary)
                self.incentive = incentive

            def calculate_salary(self):
                return self.base_salary + self.incentive

------------------Veichle  Rental   Management----------------------

class Vehicle:
    def __init__(self, model, rental_rate):
        self.model = model
        self.rental_rate = rental_rate

    def calculate_rental(self, duration):
        return self.rental_rate * duration
class Car(Vehicle):
    def __init__(self, model, rental_rate, insurance_fee):
        super().__init__(model, rental_rate)
        self.insurance_fee = insurance_fee

    def calculate_rental(self, duration):
        return (self.rental_rate * duration) + self.insurance_fee
    class Truck(Vehicle):
    def __init__(self, model, rental_rate, weight_truck):
        super().__init__(model, rental_rate)
        self.weight_truck = weight_truck

    def calculate_rental(self, duration):
        return (self.rental_rate * duration) + (self.weight_truck * 100)







