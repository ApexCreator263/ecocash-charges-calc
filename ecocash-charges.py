#!/data/data/com.termux/files/usr/bin/env python

# DevCraft project
# Ecocash Transaction Charges Calculator
# import packages
import os
import time

#Charges 
sendToRegisteredCharges = 0.0303
sendToUnregisteredCharges = 0.033
cashOutCharges = 0.017
#Clear screen
def clear():
    # Windows = 'cls', Mac/Linux = 'clear'
    os.system('cls' if os.name == 'nt' else 'clear')


# Welcome Message
def welcomeMsg():
    print('''
-----------------------------------------
Ecocash Charges Enquiry \n \n
Welcome Dear Customer
-----------------------------------------
''')


#Exit menu
def exitMenu():
    exitOption = input('\n \nPress: \n1 to exit \n2 to return to main menu \n \n>>>  ')
    while True:
      if exitOption == '1':
        break
      else:
        clear()
        mainMenu()


#Cash In option menu
def cashIn():
    print('Cash In/ Deposit')
    print('\n \n0% charges \nDeposit freely')
    exitMenu()

#Send Money to Registered User
def sendMoneyToRegisteredUser():
    clear()
    print('Send Money to Registered User')
    #Get amount from user
    moneyToBeSent = int(input('\n \nEnter amount >>>  '))
    #Calculate charges
    match moneyToBeSent:
      case a if a < 5.01:
        total = moneyToBeSent
        total = round(total, 2)
        print(f'Total needed: ${total}')
      case a if a > 5:
        sendToRegisteredCharges = 0.0303
        total = moneyToBeSent + (moneyToBeSent * sendToRegisteredCharges)
        total = round(total, 2)
        print(f'Total needed: ${total}')
        exitMenu()


#Send Money to Unregistered User
def sendMoneyToUnregisteredUser():
    clear()
    print('Send Money to Unregistered User')
    #Get amount from user
    moneyToBeSent = int(input('\n \nEnter amount >>>  '))
    #Calculate charges
    total = moneyToBeSent + (moneyToBeSent * sendToUnregisteredCharges)
    total = round(total, 2)
    print(f'Total needed: ${total}')
    exitMenu()

# Cash out
def cashOut():
    clear()
    print('Cash Out/ Withdraw')
    #Get amount from user
    moneyToWithdraw = int(input('\n \nEnter amount >>>  '))
    #Calculate charges
    total = moneyToWithdraw + (moneyToWithdraw * cashOutCharges)
    total = round(total, 2)
    print(f'Total needed: ${total}')
    exitMenu()

#Limits
def limits():
    print('''
\n \n
Ecocash USD Limits 
\n \n
1. Send Money P2P - Registered 
Per transaction: $500  
Per day: $1000 
Per month: $1000 
\n \n
2. Cash Out / Withdraw
Per transaction: $500  
Per day: $1000-$2000 
\n \n
3. Cash In / Deposit
Per transaction: $500 
Per day/month: $10,000+
\n \n
4. Send to Unregistered
Per transaction: $100-$300
''')
    exitMenu()


#Main Menu 
def mainMenu():
    print('''
\n \nMenu \n\n
Select one of the following options\n \n
1. Cash In / Deposit
2. Send money to Registered User
3. Send money to Unregistered User
4. Cash Out / Withdraw
5. Limits
-----------------------------------------
''')
    option = input('\n \nEnter Option: ')
    #Cash In
    if option == '1':
        clear()
        cashIn()
    #Send money to Registered User
    elif option == '2':
        clear()
        sendMoneyToRegisteredUser()
    #Send Money to Unregistered User
    elif option == '3':
        clear()
        sendMoneyToUnregisteredUser()
    #Cash Out
    elif option == '4':
        clear()
        cashOut()
    #Limits
    elif option == '5':
        clear()
        limits()
    else:
        print('Wrong Option')
        time.sleep(0.5)
        clear()
        mainMenu()



    


welcomeMsg()
mainMenu()



