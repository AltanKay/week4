class Customer:
    def __init__(self, name: str, surname: str, tc_identification: str, phone: str):
        self.name = name
        self.surname = surname
        self.tc_identification = tc_identification
        self.phone = phone

    def display_information(self) -> None:
        print(
            f"Customer: {self.name} {self.surname} | "
            f"TC ID: {self.tc_identification} | Phone: {self.phone}"
        )


class Account:
    def __init__(self, customer: Customer, account_number: str, balance: float = 0.0):
        self.customer = customer
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        print(f"Deposited {amount:.2f}. New balance: {self.balance:.2f}")

    def money_check(self, amount: float) -> None:
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return
        if amount > self.balance:
            print(
                f"Insufficient balance! Requested {amount:.2f}, "
                f"available balance is {self.balance:.2f}."
            )
            return
        self.balance -= amount
        print(f"Withdrew {amount:.2f}. Remaining balance: {self.balance:.2f}")

    def display_balance(self) -> None:
        print(f"Account ({self.account_number}) Balance: {self.balance:.2f}")


# Example usage
customer1 = Customer("Zeynep", "Kaya", "12345678901", "+90 555 123 45 67")
account1 = Account(customer1, "TR-1001", balance=500.0)

account1.customer.display_information()
account1.display_balance()

account1.deposit(250.0)
account1.money_check(900.0)  # Blocked due to insufficient balance
account1.money_check(300.0)  # Succeeds
account1.display_balance()