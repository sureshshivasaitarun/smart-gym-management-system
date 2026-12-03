from models.payment import payment
from models.member import member
class payment_service:
    def process_payment(self, payment_id, member_obj, amount, payment_method):
        if member_obj is None:
            raise ValueError("Member object cannot be None")
        elif not isinstance(member_obj,member):
            raise TypeError("Invalid Member object")
        if member_obj.membership is None:
            raise ValueError("Member has no membership")
        payment_obj = payment(payment_id,member_obj,amount,payment_method,status = "PAID")
        payment_obj.process_payment()
        return payment_obj