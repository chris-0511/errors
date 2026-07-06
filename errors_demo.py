"""簡單的 Python error handling 範例。"""


class InsufficientBalanceError(Exception):
    """自訂例外：餘額不足。"""

    def __init__(self, balance: float, amount: float):
        self.balance = balance
        self.amount = amount
        super().__init__(f"餘額不足：目前 {balance}，欲提領 {amount}")


def withdraw(balance: float, amount: float) -> float:
    if amount <= 0:
        raise ValueError("提領金額必須大於 0")
    if amount > balance:
        raise InsufficientBalanceError(balance, amount)
    return balance - amount


def parse_int(text: str) -> int:
    """示範 exception chaining：raise ... from ..."""
    try:
        return int(text)
    except ValueError as e:
        raise RuntimeError(f"無法解析 '{text}' 為整數") from e


if __name__ == "__main__":
    for amount in (30, -5, 200):
        try:
            remaining = withdraw(100, amount)
        except ValueError as e:
            print(f"參數錯誤: {e}")
        except InsufficientBalanceError as e:
            print(f"業務錯誤: {e}")
        else:
            print(f"提領 {amount} 成功，剩餘 {remaining}")
        finally:
            print("--- 交易結束 ---")

    try:
        parse_int("abc")
    except RuntimeError as e:
        print(f"{e}（原因: {e.__cause__!r}）")
