#parent class
class Mpesa:
    def __init__(self,phone_number,amount):
        self.phone_number=phone_number
        self.amount=amount
    def transaction_info(self):
        return f"Phone: {self.phone_number}, Amount: {self.amount}"
#child class
class SendMoney(Mpesa):
    def send(self):
        return f"Sending Kes {self.amount} to {self.phone_number}"
class WithdarwMoney(Mpesa):
    def Withdraw(self):
        return f"Withdrawing {self.amount} from {self.phone_number}"
#Create objects
t1=SendMoney("0712345678",2600)
print(t1.send())