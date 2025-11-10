from bank import Bank
from account import Account

def main():
    """
    Main function to demonstrate the banking system
    """
    # Create a bank
    my_bank = Bank("Python Savings Bank")
    
    # Add customers
    my_bank.add_customer("John", "Doe")
    my_bank.add_customer("Jane", "Smith")
    my_bank.add_customer("Bob", "Johnson")
    
    # Create accounts for customers
    john_account = Account(1000.0)
    jane_account = Account(2500.0)
    bob_account = Account(500.0)
    
    # Assign accounts to customers
    my_bank.get_customer(0).set_account(john_account)
    my_bank.get_customer(1).set_account(jane_account)
    my_bank.get_customer(2).set_account(bob_account)
    
    # Display bank information
    print("=" * 50)
    print(my_bank)
    print("=" * 50)
    
    # Display all customers and their account details
    print("\nCustomer Details:")
    print("-" * 30)
    for i in range(my_bank.get_num_of_customers()):
        customer = my_bank.get_customer(i)
        print(f"{i+1}. {customer}")
    
    # Perform some banking operations
    print("\nBanking Operations:")
    print("-" * 30)
    
    # John deposits money
    john = my_bank.get_customer(0)
    john_account = john.get_account()
    print(f"\nBefore deposit - {john}")
    john_account.deposit(500.0)
    print(f"After depositing $500 - {john}")
    
    # Jane withdraws money
    jane = my_bank.get_customer(1)
    jane_account = jane.get_account()
    print(f"\nBefore withdrawal - {jane}")
    success = jane_account.withdraw(1000.0)
    if success:
        print(f"After withdrawing $1000 - {jane}")
    else:
        print("Withdrawal failed!")
    
    # Bob tries to withdraw more than balance
    bob = my_bank.get_customer(2)
    bob_account = bob.get_account()
    print(f"\nBob's current balance - ${bob_account.get_balance():.2f}")
    success = bob_account.withdraw(1000.0)
    if success:
        print("Withdrawal successful!")
    else:
        print("Withdrawal failed: Insufficient funds!")
    
    # Display final balances
    print("\n" + "=" * 50)
    print("Final Account Summary:")
    print("=" * 50)
    for i in range(my_bank.get_num_of_customers()):
        customer = my_bank.get_customer(i)
        account = customer.get_account()
        if account:
            print(f"{customer.get_first_name()} {customer.get_last_name()}: ${account.get_balance():.2f}")

if __name__ == "__main__":
    main()