# 🟡 Medium (__init__ + super())
# Q4. 💳 Payment System
# Abstract class Payment, abstract method pay(amount)
# UPI(upi_id) → "₹500 paid via UPI (ritik@upi)"
# Card(card_last4) → "₹500 paid via Card ending 1234"
# Cash() → "₹500 paid in cash"
# Function checkout(payment, amount)

# 💡 Hint: pay mein amount parameter hai, child mein bhi same parameter likhna.

from abc import ABC , abstractmethod

class Payment(ABC):

    @abstractmethod
    def __init__(self,upi_id):
        self.upi_id = upi_id

        