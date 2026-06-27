class Bank:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance   

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"{amount} added to the account")
        else:
            print("invalid amount")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("insufficient balance")
        else:
            self.__balance -= amount
            print(f"{amount} withdrawn from the account")

    def balance_check(self):
        return self.__balance


acc = Bank("Rahul",100000)

acc.deposit(10000)
acc.withdraw(5000)
print("Balance:",acc.balance_check())

