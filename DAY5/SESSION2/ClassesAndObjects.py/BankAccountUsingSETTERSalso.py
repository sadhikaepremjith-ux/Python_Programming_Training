class BankAccount:
    #CONSTRUCTOR
    def __init__(self,balance,name):
        self.name=name
        self.__balance=balance
    # GETTERS
    def get_balance(self):
        return self.__balance
    #SETTERS
    def set_balance(self,amount):
        if amount>0:
            self.__balance+=amount
        else:
            print("INVALID BALANCE AMOUNT")
    
    
#MAIN
account=BankAccount(500,"BAVITH")
#print(account.__balance)
print(account.get_balance())   #get_balance() is also an constructor. there are 2 constructors
#here the balance cannot be got as its private variable so to get that we used the getters(get__balance)
account.set_balance(500)
print("Total after adding",account.get_balance())