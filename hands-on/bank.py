"""
TASK: Create a BankAccount class.

Requirements:
1. Each account should have an owner name and a starting balance. (starting balance should not be zero or less than)
2. create a custom error to handle zero balance.
3. Provide a method to deposit money.
4. Provide a method to withdraw money (only if sufficient balance).
5. create a custom error to handle insufficient balance
6. Provide a method to check current balance.
7. provide a method for transfer from tosins account to daniella
8. create custom error to handle accounts that do not exists
9. Add proper error handling for invalid amounts, accounts and anything that might go wrong.

Example Usage:
    acc = BankAccount("Alice", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc.get_balance())  # 1300
"""

# Custom Errors - IMPLEMENT THESE
class InvalidBalanceError(Exception):
    def __init__(self, message ="Insufficent Balance Provided, Balance should be greater than zero"):
        super().__init__(message)

class InsufficientBalanceError(Exception):
    def __init__(self, message ="Insufficent Balance"):
        super().__init__(message)

class AccountDoesNotExistError(Exception):
    def __init__(self, message ="Account Does not exist"):
        super().__init__(message)

class InvalidAmountError(Exception):
    def __init__(self, message ="Invalid Amount, Amount should be greater than zero"):
        super().__init__(message)

class InvalidAccountNameError(Exception):
    def __init__(self, message ="Invalid Account Name, Name should contain only alphabets and not be empty"):
        super().__init__(message)


class BankAccount:
    # Class variable to store all accounts
    accounts = {}
    
    def __init__(self, owner: str, initial_balance: float):
        """
        Initialize bank account.
        Raises InvalidBalanceError if initial_balance <= 0
        Raises InvalidAccountNameError if owner is not string or empty
        """
        # TODO: Implement this method
        try:
            if initial_balance <= 0:
                raise InvalidBalanceError
            if owner == "" or not isinstance(owner, str):
                raise InvalidAccountNameError
            
            self.owner = owner
            self.balance = initial_balance
            BankAccount.accounts[owner] = self
        except InvalidBalanceError as e:
            print(e)        
        except InvalidAccountNameError as e:
            print(e)
            raise
    
    def deposit(self, amount: float) -> bool:
        """
        Deposit money into account.
        Returns True if successful.
        Raises InvalidAmountError if amount <= 0
        """
        # TODO: Implement this method
        try:
            if amount <= 0:
                raise InvalidAmountError
            
            self.balance += amount
            return True
        except InvalidAmountError as e:
            print(e)
            return False
    
    def withdraw(self, amount: float) -> bool:
        """
        Withdraw money from account.
        Returns True if successful.
        Raises InsufficientBalanceError if not enough funds
        Raises InvalidAmountError if amount <= 0
        """
        # TODO: Implement this method
        try:
            if amount <= 0:
                raise InvalidAmountError
            elif amount > self.balance:
                raise InsufficientBalanceError
            else:
                self.balance -= amount
                return True
        except InvalidAmountError as e:
            print(e)
            return False
        except InsufficientBalanceError as e:
            print(e)
            return False
    
    def get_balance(self) -> float:
        """
        Return current balance.
        """
        # TODO: Implement this method
        return self.balance
    
    def get_owner(self) -> str:
        """
        Return account owner name.
        """
        # TODO: Implement this method
        return self.owner
    
    @classmethod
    def transfer(cls, from_account: str, to_account: str, amount: float) -> bool:
        """
        Transfer money between accounts.
        Returns True if successful.
        Raises AccountDoesNotExistError if either account doesn't exist
        Raises InsufficientBalanceError if from_account has insufficient funds
        Raises InvalidAmountError if amount <= 0
        """
        # TODO: Implement this method
        try:
            if amount <= 0:
                raise InvalidAmountError
            if from_account not in cls.accounts or to_account not in cls.accounts:
                raise AccountDoesNotExistError
            else:
                from_acc = cls.accounts[from_account]
                to_acc = cls.accounts[to_account]
            if from_acc.balance < amount:
                raise InsufficientBalanceError
            else:
                from_acc.balance -= amount
                to_acc.balance += amount
                return True
        except InvalidAmountError as e:
            print(e)
            return False
        except AccountDoesNotExistError as e:
            print(e)
            return False
        except InsufficientBalanceError as e:
            print(e)
            return False
    
    @classmethod
    def account_exists(cls, account_name: str) -> bool:
        """
        Check if account exists.
        Returns True if account exists, False otherwise.
        """
        # TODO: Implement this method
        if account_name in cls.accounts:
            return True
        else:
            return False
    
    @classmethod
    def get_all_accounts(cls) -> dict:
        """
        Get all accounts.
        Returns dictionary of all accounts.
        """
        # TODO: Implement this method
        return cls.accounts
    



acc = BankAccount("", 500)
#acc.deposit(50)
#acc.withdraw(200)
#print(acc.get_balance())  # 1300