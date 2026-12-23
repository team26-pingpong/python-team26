class SavingAccount():
    def __init__(self):
        self.name = ""
        self.account_balance = 0

    def makeDeposit(self):
        amount = int(input("deposit: "))
        if (amount > 0):
            self.account_balance += amount
        else:
            print("Eksi para yükleyemezsin")
        self.mainMenu()

    def makeWithdrawal(self):
        amount = int(input("withdrawal: "))
        if amount > 0 and self.account_balance > amount:
            self.account_balance -= amount
        else:
            print("yetersiz bakiye")
        self.mainMenu()

    def setName(self, name):
        self.name = name
    
    def mainMenu(self):
        print(f"\n\nHello  {self.name}\naccount balance: {self.account_balance}\n")
        answer = input("D: Deposit, W: withdrawal, Q: quit\n")
        answer = answer.upper()
        if answer == 'D':
            self.makeDeposit()

        elif answer == "W":
            self.makeWithdrawal()

        elif answer == 'Q':
            pass

        else:
            self.mainMenu()


def main():
    acct = SavingAccount()
    name = input("name: ")
    
    acct.setName(name)
    acct.mainMenu()

main()