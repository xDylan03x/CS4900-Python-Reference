class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = {}

    def create_account(self, account_id, initial_balance=0):
        if account_id in self.accounts:
            raise ValueError("Account already exists.")
        self.accounts[account_id] = Account(account_id, initial_balance)

    def get_account(self, account_id):
        if account_id not in self.accounts:
            raise ValueError("Account does not exist.")
        return self.accounts[account_id]


class Account:
    def __init__(self, account_id, initial_balance=0):
        self.account_id = account_id
        self.balance = initial_balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount

    def get_balance(self):
        return self.balance


class SuperAccount(Account):
    def __init__(self, account_id, initial_balance=0):
        super().__init__(account_id, initial_balance)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        self.balance -= amount


if __name__ == "__main__":
    bank = Bank("MyBank")
    bank.create_account("12345", 1000)
    account = bank.get_account("12345")
    account.deposit(500)
    print(f"Balance after deposit: {account.get_balance()}")
    account.withdraw(200)
    print(f"Balance after withdrawal: {account.get_balance()}")
    super_account = SuperAccount("67890", 300)
    super_account.withdraw(600)
    print(f"SuperAccount balance after overdraft withdrawal: {super_account.get_balance()}")
