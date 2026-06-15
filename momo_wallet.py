import logging
import sys

# --- Custom Exceptions ---
class InvalidAmountError(Exception):
    """Raised when the transaction amount is <= 0."""
    pass

class InsufficientBalanceError(Exception):
    """Raised when trying to transfer more than the current balance."""
    pass

# --- Classes ---
class TransactionLogger:
    """Handles logging configuration and operations."""
    def __init__(self, log_file="momo_transactions.log"):
        self.logger = logging.getLogger("MoMoLogger")
        self.logger.setLevel(logging.DEBUG)
        
        # Prevent adding multiple handlers if instantiated multiple times
        if not self.logger.handlers:
            fh = logging.FileHandler(log_file)
            fh.setLevel(logging.DEBUG)
            formatter = logging.Formatter(
                "%(asctime)s - %(levelname)s - %(message)s"
            )
            fh.setFormatter(formatter)
            self.logger.addHandler(fh)

    def info(self, message):
        self.logger.info(message)

    def warning(self, message):
        self.logger.warning(message)

    def error(self, message):
        self.logger.error(message)


class Wallet:
    """Represents a MoMo wallet handling core financial transactions."""
    def __init__(self):
        self.balance = 0
        self.logger = TransactionLogger()

    def deposit(self, amount):
        """Deposits money into the wallet."""
        if amount <= 0:
            self.logger.error(
                f"InvalidAmountError: Attempted to process {amount} VND."
            )
            raise InvalidAmountError("Số tiền giao dịch phải lớn hơn 0.")
        
        self.balance += amount
        self.logger.info(
            f"Deposit successful: +{amount} VND. "
            f"Current Balance: {self.balance}"
        )
        return self.balance

    def transfer(self, phone, amount):
        """Transfers money from the wallet to a specific phone number."""
        if amount <= 0:
            self.logger.error(
                f"InvalidAmountError: Attempted to process {amount} VND."
            )
            raise InvalidAmountError("Số tiền giao dịch phải lớn hơn 0.")
        
        if amount > self.balance:
            self.logger.error(
                f"InsufficientBalanceError: Attempted to transfer "
                f"{amount} VND with balance {self.balance} VND."
            )
            raise InsufficientBalanceError(
                "Giao dịch thất bại: Số dư của bạn không đủ."
            )

        if amount >= 10000000:
            self.logger.warning(
                f"High value transaction detected: {amount} VND to {phone}"
            )

        self.balance -= amount
        self.logger.info(
            f"Transfer successful: -{amount} VND to {phone}. "
            f"Current Balance: {self.balance}"
        )
        return self.balance

    def get_balance(self):
        """Returns the current wallet balance."""
        self.logger.info(f"Balance checked. Current Balance: {self.balance}")
        return self.balance

# --- CLI Functions ---
def display_menu():
    """Displays the main menu options to the user."""
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("===============================================")

def main():
    """Main function to run the CLI application."""
    wallet = Wallet()
    
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-4): ")

        if choice == '1':
            print("\n--- NẠP TIỀN VÀO VÍ ---")
            try:
                amount_str = input("Nhập số tiền cần nạp: ")
                amount = int(amount_str)
                wallet.deposit(amount)
                print(f"\nNạp tiền thành công: +{amount:,} VND")
                print(f"Số dư hiện tại: {wallet.balance:,} VND")
            except ValueError:
                wallet.logger.error(
                    "ValueError: Invalid numeric input for deposit."
                )
                print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
            except InvalidAmountError as e:
                print(f"\nLỗi: {e}")

        elif choice == '2':
            print("\n--- CHUYỂN TIỀN ---")
            try:
                phone = input("Nhập số điện thoại người nhận: ")
                if len(phone) != 10 or not phone.isdigit():
                    print("\nLỗi: Số điện thoại không hợp lệ (phải 10 số).")
                    continue
                    
                amount_str = input("Nhập số tiền cần chuyển: ")
                amount = int(amount_str)
                wallet.transfer(phone, amount)
                print(f"\nChuyển tiền thành công tới số điện thoại {phone}.")
                print(f"Số tiền đã chuyển: {amount:,} VND")
                print(f"Số dư còn lại: {wallet.balance:,} VND")
            except ValueError:
                wallet.logger.error(
                    "ValueError: Invalid numeric input for transfer."
                )
                print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
            except InsufficientBalanceError as e:
                print(f"\n{e}")
            except InvalidAmountError as e:
                print(f"\nLỗi: {e}")

        elif choice == '3':
            print("\n--- SỐ DƯ VÍ MOMO ---")
            balance = wallet.get_balance()
            print(f"Số dư hiện tại: {balance:,} VND")

        elif choice == '4':
            print("\nCảm ơn bạn đã sử dụng dịch vụ")
            wallet.logger.info("System shutdown")
            sys.exit()
            
        else:
            print("\nLựa chọn không hợp lệ. Vui lòng chọn lại.")

if __name__ == "__main__":
    main()