class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def account_type(self):
        return "Account"

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive")
        else:
            self._balance += amount

    def withdraw(self, amount):
        if amount > self._balance:
            print(f"Insufficient funds for {self.owner}")
            return False
        else:
            self._balance -= amount
            return True

    def month_end(self):
        pass

    def describe(self):
        return f"{self.account_type()} | {self.owner} | Balance: {self.balance:,} VND"


class SavingsAccount(BankAccount):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate
        self.withdrawals = 0

    def account_type(self):
        return "Savings"

    def withdraw(self, amount):
        if self.withdrawals >= 2:
            print(f"Withdrawal limit reached for {self.owner}")
            return False
        else:
            result = super().withdraw(amount)

            if result == True:
                self.withdrawals += 1

            return result

    def month_end(self):
        interest = int(self.balance * self.interest_rate)
        self.deposit(interest)
        self.withdrawals = 0
        print(f"Interest paid to {self.owner}: {interest:,} VND")


class CheckingAccount(BankAccount):
    def __init__(self, owner, balance, overdraft_limit):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    def account_type(self):
        return "Checking"

    def withdraw(self, amount):
        if amount > self.balance + self.overdraft_limit:
            print(f"Overdraft limit exceeded for {self.owner}")
            return False
        else:
            self._balance -= amount
            return True

    def month_end(self):
        if self.balance < 0:
            self._balance -= 50000
            print(f"Overdraft fee charged to {self.owner}: 50,000 VND")



account1 = BankAccount("Nam", 1000000)
account2 = SavingsAccount("Minh", 10000000, 0.05)
account3 = CheckingAccount("An", 1000000, 500000)


account1.deposit(500000)
account1.withdraw(200000)
print(account1.describe())


account2.withdraw(100000)
account2.withdraw(200000)
account2.withdraw(300000)

account2.month_end()
print(account2.describe())


account3.withdraw(1400000)
account3.month_end()
print(account3.describe())