class BankAccount:
    #CONSTRUCTOR
    def __init__(self,balance,name):
        self.name=name
        self.__balance=balance
    # GETTERS
    def get_balance(self):
        return self.__balance
    
    
#MAIN
account=BankAccount(500,"BAVITH")
#print(account.__balance)
print(account.get_balance())