class Bank:
    def __init__(self, name, interest_rate, dept_limit, total_dept):
        self.name = name 
        self.interest_rate = interest_rate
        self.dept_limit = dept_limit
        self.total_dept = total_dept




class Vadeli(Bank):
    def __init__(self, *bank_parameters, count:int=0):
        super().__init__(*bank_parameters)
        self.count = count

    def addMoney(self, amount):
        self.count += amount

    def sentMoney(self, amount):
        if (self.count - amount >= 0):
            self.count -= amount
        else:
            raise BankErrors('You dont have money enough')

    def takeDept(self, amount):
        if (amount < 0):
            raise BankErrors('You cannot take dept to bank')
        if (self.dept_limit - (self.total_dept + amount) >= 0):
            self.total_dept += amount
        else:
            raise BankErrors('You should increase limit')

    def __str__(self):
        return f"money: {self.count}, dept: {self.total_dept}, limit: {self.dept_limit-self.total_dept}"

class BankErrors(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

    
def topla(*args, maximum):
    total = 0
    for num in args:
        total += num

    return min(maximum, total)

def main():
    vadeli1 = Vadeli("vadeli altin", 36, 30000, 0, count=0)

    vadeli1.addMoney(15)
    vadeli1.takeDept(14000)

    print(vadeli1)

    total = topla(1, 2, 3, 4, 5, 5, 5, 5, maximum=25)
    print(total)


if __name__ == "__main__":
    main()


