#!/data/data/com.termux/files/usr/bin/env python

# DevCraft project
# Ecocash Transaction Charges Calculator
import os
import time

# Charges 
SEND_TO_REGISTERED_CHARGES = 0.0303
SEND_TO_UNREGISTERED_CHARGES = 0.033
CASH_OUT_CHARGES = 0.017
MIN_REGISTERED_AMOUNT = 5.01

# Clear screen
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_numeric_input(prompt):
    """Get validated numeric input from user"""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a positive amount.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def get_menu_choice(prompt, valid_options):
    """Get validated menu choice from user"""
    while True:
        choice = input(prompt).strip()
        if choice in valid_options:
            return choice
        print(f"Invalid option. Please enter one of: {', '.join(valid_options)}")

# Welcome Message
def welcome_msg():
    print('''
-----------------------------------------
Ecocash Charges Enquiry

Welcome Dear Customer
-----------------------------------------
''')

# Exit menu
def exit_menu():
    choice = get_menu_choice('\nPress:\n1 to exit\n2 to return to main menu\n\n>>> ', ['1', '2'])
    if choice == '1':
        clear()
        print("Thank you for using Ecocash Charges Calculator!")
        return False
    else:
        return True

# Cash In option menu
def cash_in():
    print('Cash In / Deposit')
    print('\n0% charges\nDeposit freely\n')
    return exit_menu()

# Send Money to Registered User
def send_money_to_registered_user():
    clear()
    print('Send Money to Registered User')
    
    money_to_send = get_numeric_input('\nEnter amount >>> $')
    
    if money_to_send < MIN_REGISTERED_AMOUNT:
        total = money_to_send
    else:
        total = money_to_send * (1 + SEND_TO_REGISTERED_CHARGES)
    
    total = round(total, 2)
    print(f'\nTotal needed: ${total}')
    
    return exit_menu()

# Send Money to Unregistered User
def send_money_to_unregistered_user():
    clear()
    print('Send Money to Unregistered User')
    
    money_to_send = get_numeric_input('\nEnter amount >>> $')
    total = money_to_send * (1 + SEND_TO_UNREGISTERED_CHARGES)
    total = round(total, 2)
    
    print(f'\nTotal needed: ${total}')
    
    return exit_menu()

# Cash out
def cash_out():
    clear()
    print('Cash Out / Withdraw')
    
    money_to_withdraw = get_numeric_input('\nEnter amount >>> $')
    total = money_to_withdraw * (1 + CASH_OUT_CHARGES)
    total = round(total, 2)
    
    print(f'\nTotal needed: ${total}')
    
    return exit_menu()

# Limits
def limits():
    print('''
Ecocash USD Limits 

1. Send Money P2P - Registered 
   Per transaction: $500  
   Per day: $1000 
   Per month: $1000 

2. Cash Out / Withdraw
   Per transaction: $500  
   Per day: $1000-$2000 

3. Cash In / Deposit
   Per transaction: $500 
   Per day/month: $10,000+

4. Send to Unregistered
   Per transaction: $100-$300
''')
    return exit_menu()

# Main Menu 
def main_menu():
    while True:
        print('''
Menu

Select one of the following options

1. Cash In / Deposit
2. Send money to Registered User
3. Send money to Unregistered User
4. Cash Out / Withdraw
5. Limits
-----------------------------------------
''')
        option = get_menu_choice('\nEnter Option: ', ['1', '2', '3', '4', '5'])
        
        clear()
        
        if option == '1':
            if not cash_in():
                break
        elif option == '2':
            if not send_money_to_registered_user():
                break
        elif option == '3':
            if not send_money_to_unregistered_user():
                break
        elif option == '4':
            if not cash_out():
                break
        elif option == '5':
            if not limits():
                break

if __name__ == "__main__":
    welcome_msg()
    main_menu()
