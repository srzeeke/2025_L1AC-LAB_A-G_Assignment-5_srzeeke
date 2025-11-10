from account import Account

class Customer:
    """
    Customer class representing a bank customer with personal details and account
    """
    
    def __init__(self, first_name: str, last_name: str):
        """
        Initialize customer with name
        
        Args:
            first_name (str): Customer's first name
            last_name (str): Customer's last name
        """
        self._first_name = first_name
        self._last_name = last_name
        self._account = None
    
    def get_first_name(self) -> str:
        """
        Get customer's first name
        
        Returns:
            str: First name
        """
        return self._first_name
    
    def get_last_name(self) -> str:
        """
        Get customer's last name
        
        Returns:
            str: Last name
        """
        return self._last_name
    
    def get_account(self):
        """
        Get customer's account
        
        Returns:
            Account: Customer's account object or None
        """
        return self._account
    
    def set_account(self, account: Account):
        """
        Set customer's account
        
        Args:
            account (Account): Account object to assign to customer
        """
        self._account = account
    
    def __str__(self):
        account_info = "No account" if self._account is None else str(self._account)
        return f"Customer: {self._first_name} {self._last_name} - {account_info}"