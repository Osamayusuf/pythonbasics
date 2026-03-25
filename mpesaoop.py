class MpesaAccount:
  def __init__(self,name,phone,balance):
    self.name=name
    self.phone=phone
    self.balance=balance
  def deposit(self,amount):
    self.balance +=amount
    print("deposited ",amount)  
    print(f"your balance is {self.balance}")


  def withdraw(self,amount):
    if amount <= self.balance:
      self.balance -=amount 
      print(f"withdrawn {amount}")
      print(f"new balance is {self.balance}")
    else:
      print(f"insufficient balance")
  def check_balance(self):
      print(f"balance is {self.balance}")

user1=MpesaAccount("Osama",254746844851,1000) 
user1.check_balance()
user1.deposit(300)   
user1.withdraw(200)  
user1.withdraw(500)
 
user2=MpesaAccount("Osama",254746844851,90000000) 
user2.check_balance()
user2.deposit(60)   
user2.withdraw(70)  
user2.withdraw(50)
