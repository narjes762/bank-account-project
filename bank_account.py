
class BankAccount:

    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = is_active
        self.balance = balance
        self._history = []

    # مدیریت موجودی
    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")

        self._balance = value

    # تاریخچه تراکنش‌ها
    @property
    def history(self):
        return self._history.copy()

    # واریز وجه
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")

        self.balance = self.balance + amount
        self._history.append(f"Deposit: {amount}")

    # برداشت وجه
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")

        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")

        self.balance = self.balance - amount
        self._history.append(f"Withdraw: {amount}")

    # تعداد تراکنش‌ها
    def __len__(self):
        return len(self._history)

    # دسترسی به تراکنش‌ها
    def __getitem__(self, index):
        return self._history[index]

    # نمایش اطلاعات حساب
    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount('{self.owner}', {self.balance})"

    # مقایسه حساب‌ها
    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance

    def __gt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance > other.balance

    # جمع دو حساب
    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = self.owner + " & " + other.owner
        new_balance = self.balance + other.balance

        return BankAccount(new_owner, new_balance)

    # افزایش موجودی با +=
    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    # غیرفعال کردن حساب
    def close_account(self):
        self.is_active = False

    # تبدیل موجودی به float
    def __float__(self):
        return float(self.balance)

    # بررسی وضعیت حساب
    def __bool__(self):
        return self.is_active and self.balance > 0


# تابع اصلی برنامه
def main():

    print("===== Bank Account Project =====")

    # ساخت حساب اول
    account = BankAccount("Ali", 5000)
    print(account)

    # واریز و برداشت
    account.deposit(2000)
    account.withdraw(1000)

    print("History:", account.history)
    print("Number of transactions:", len(account))

    # دسترسی به تراکنش اول
    print("First transaction:", account[0])

    # تست موجودی منفی
    try:
        account.balance = -500
    except ValueError as e:
        print("Error:", e)

    # ساخت حساب دوم
    acc2 = BankAccount("Reza", 3000)

    # تست مقایسه
    print("Accounts equal:", account == acc2)
    print("First account greater:", account > acc2)

    # جمع دو حساب
    acc3 = account + acc2
    print("Combined account:", acc3)

    # تست عملگر +=
    account += 1000
    print("After += :", account)

    # غیرفعال کردن حساب
    account.close_account()

    try:
        account.deposit(500)
    except ValueError as e:
        print("Error:", e)

    # تبدیل موجودی به float
    print("Float balance:", float(account))

    # بررسی وضعیت منطقی
    if account:
        print("Account is active")
    else:
        print("Account is inactive or has no balance")


if __name__ == "__main__":
    main()
    
