class Account:
    """
    Account class representing a bank account with balance operations
    """
    
    def __init__(self, balance: float = 0.0):
        """
        Initialize account with initial balance
        
        Args:
            balance (float): Initial account balance
        """
        self._balance = balance
    
    def get_balance(self) -> float:
        """
        Get current account balance
        
        Returns:
            float: Current balance
        """
        return self._balance
    
    def deposit(self, amount: float) -> bool:
        """
        Deposit money into account
        
        Args:
            amount (float): Amount to deposit
            
        Returns:
            bool: True if successful, False otherwise
        """
        if amount > 0:
            self._balance += amount
            return True
        return False
    
    def withdraw(self, amount: float) -> bool:
        """
        Withdraw money from account
        
        Args:
            amount (float): Amount to withdraw
            
        Returns:
            bool: True if successful, False otherwise
        """
        if amount > 0 and amount <= self._balance:
            self._balance -= amount
            return True
        return False
    
    def __str__(self):
        return f"Account Balance: ${self._balance:.2f}"