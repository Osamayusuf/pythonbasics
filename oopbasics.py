from abc import ABC,abstractmethod
class MpesaAccount :
  # encapsulation
  def  __init__(self,name,balance):
    self.name=name
    self.balance=balance
  def deposit(self,amount):
    self._balance+=amount
    print(f"{amount}deposited. balance {self.balance}")
  def withdraw(self,amount):
     if amount <= self._balance:
       self._balance
       print(f"{amount} withdrawn. balance: {self._balance}")  
       return True 
     return False
  def get_balance(self):
    return self._balance
  
  # abstraction
class mpesaService(ABC):
   @abstractmethod
   def access_service(self,account,amount):
     pass
   
class SendMoney(MpesaAccount):
    def send_money(self,account,amount):
       return account.withdraw(amount)

    def access_service(self, account, amount):
        if account.withdraw(amount):
            print(f"Sent {amount} to another user.")
        else:
            print("Transaction failed: insufficient balance.")


account=MpesaAccount("Daniel",1000)
send_money=SendMoney ()
send_money.access_service(account,1000)

  
