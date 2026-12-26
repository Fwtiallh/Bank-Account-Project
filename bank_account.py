
class BankAccount:

    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = is_active
        self._history = []
        self.balance = balance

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

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")

        self.balance = self.balance + amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")

        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")

        self.balance = self.balance - amount
        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance!r})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance

    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return BankAccount(
            f"{self.owner} & {other.owner}",
            self.balance + other.balance
        )

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance != 0


def main():

    print("ساخت حساب اول")

    account = BankAccount("Ali", 5000)
    print(account)
    print(repr(account))

    print("\nعملیات واریز و برداشت")

    account.deposit(2000)
    account.withdraw(1000)

    print("تاریخچه تراکنش‌ها:", account.history)
    print("تعداد تراکنش‌ها:", len(account))

    print("\nتست دسترسی به تاریخچه")

    print("اولین تراکنش:", account[0])
    print("دومین تراکنش:", account[1])

    print("\nتست موجودی منفی")

    try:
        account.balance = -500
    except ValueError as e:
        print("خطا:", e)

    print("\nساخت حساب دوم")

    acc2 = BankAccount("Reza", 3000)
    print(acc2)

    print("\nتست مقایسه حساب‌ها")

    print("برابری دو حساب:", account == acc2)
    print("بزرگ‌تر بودن حساب اول:", account > acc2)
    print("کوچک‌تر بودن حساب اول:", account < acc2)

    print("\nتست عملگر جمع")

    acc3 = account + acc2
    print(acc3)

    print("\nتست عملگر +=")

    account += 1000
    print(account)

    print("\nتست غیرفعال کردن حساب")

    account.close_account()

    try:
        account.deposit(500)
    except ValueError as e:
        print("خطا:", e)

    try:
        account.balance = 10000
    except ValueError as e:
        print("خطا:", e)

    print("\nتست تبدیل نوع")

    print("موجودی به صورت float:", float(account))

    print("\nتست وضعیت منطقی حساب")

    if account:
        print("حساب فعال و دارای موجودی است")
    else:
        print("حساب غیرفعال است یا موجودی ندارد")

    print("\nتاریخچه نهایی حساب:")
    print(account.history)


if __name__ == "__main__":
    main()
