class BankAccount():
    def __init__(self,name,account_number,balance,account_type):
        self.name = name
        self.account_number = account_number
        self.balance = balance
        self.account_type = account_type
        self.transaction_count = 0
        self.history = []

    def deposit(self,amount):
        self.balance += amount
        self.transaction_count +=1
        self.history.append(f"Deposited Amount: ₹{amount}")
        return f"New balance : {self.balance}"

    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance -= amount
            self.transaction_count += 1
            self.history.append(f"Withdrawal Amount: ₹{amount}")
            return f"Withdrawal Successfull. remaining balance : {self.balance}"
        else: 
            return "Insufficient Balance"

    def total_transactions(self):
        return f"Total transaction : {self.transaction_count}"

    def check_balance(self):
        return f"Current balance :  ₹{self.balance}"

    def transfer(self,other_account,amount):
        if amount <= self.balance:
            self.balance -= amount
            other_account.balance += amount

            self.transaction_count += 1
            other_account.transaction_count += 1

            self.history.append(f"Transferred  ₹{amount} to {self.name} ")
            self.history.append(f"Recieved  ₹{amount} from {other_account.name} ")

            return f"₹{amount} transferred to {other_account.name}"
        else:
            return "Insufficient Balance"

    def mini_statement(self):
        print("------ Mini Statement ------")
        if len(self.history)== 0:
            print("No Transacrion Yet")

        else:
            for transaction in self.history:
                print(transaction)


    def compare_balance(self,other_account):
        if self.balance > other_account.balance:
            return f"{self.name} has more balance"
        elif self.balance < other_account.balance:
            return f"{other_account.name} has more balance"
        else:
            return f"Both account have equal balance"

    def add_interest(self,rate):
        interest = (self.balance*rate)/ 100
        self.balance+= interest
        return f"Interest added : ₹{interest}"


    def __str__(self):
        return (
            f"Name : {self.name}\n"
            f"Account_number : {self.account_number}\n"
            f"Balance : {self.balance}\n"
            f"Account_type : {self.account_type}"
            
        )

sumit = BankAccount("Sumit",73497263,15000,"Savings")
rahul = BankAccount("Rahul",73497274,1500,"Savings")

print(sumit)

print("\n",sumit.deposit(2000))

print("\n",sumit.withdraw(5000))

print("\n",sumit)

print(sumit.check_balance())
print(sumit.transfer(rahul,7000))
print(sumit.compare_balance(rahul))
print(sumit.add_interest(5))
print(sumit.total_transactions())
print(rahul.total_transactions())
sumit.mini_statement()
    