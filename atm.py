'''#Atm appilcation
account = 1000000
card =(input("insert your card:"))
pwd = int(input("enter your password:"))
while True:
    if card =="c":
        print("welcome harika")
    else:
        print("invalid")
    if pwd==1234:
        print("1234")
    else:
        print("incorrect password")
    options =int(input("choose the option 1.bank balance 2.withdraw"))
    if options==1:
        print("your amount is",account)
    elif options ==2:
        amount = int(input())
        remain = account-amount
        print("the remaining amount is",remain)
        break
    else:
       print("invalid options")'''

        
        


            


        
