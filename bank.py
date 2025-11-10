from customer import Customer

class Bank:
    """
    Bank class representing a banking institution with multiple customers
    """
    
    def __init__(self, bank_name: str):
        """
        Initialize bank with name
        
        Args:
            bank_name (str): Name of the bank
        """
        self._customers = []
        self._number_of_customers = 0
        self._bank_name = bank_name
    
    def add_customer(self, first_name: str, last_name: str):
        """
        Add a new customer to the bank
        
        Args:
            first_name (str): Customer's first name
            last_name (str): Customer's last name
        """
        new_customer = Customer(first_name, last_name)
        self._customers.append(new_customer)
        self._number_of_customers += 1
    
    def get_num_of_customers(self) -> int:
        """
        Get total number of customers in the bank
        
        Returns:
            int: Number of customers
        """
        return self._number_of_customers
    
    def get_customer(self, index: int):
        """
        Get customer at specific index
        
        Args:
            index (int): Index of customer (0-based)
            
        Returns:
            Customer: Customer object at specified index
            
        Raises:
            IndexError: If index is out of range
        """
        if 0 <= index < self._number_of_customers:
            return self._customers[index]
        raise IndexError("Customer index out of range")
    
    def get_bank_name(self) -> str:
        """
        Get bank name
        
        Returns:
            str: Bank name
        """
        return self._bank_name
    
    def __str__(self):
        return f"Bank: {self._bank_name} - Customers: {self._number_of_customers}"