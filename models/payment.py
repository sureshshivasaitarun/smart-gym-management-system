from .member import member
class payment:
    def __init__(self,payment_id,member_object,amount,payment_method,status):
        if not isinstance(member_object,member):
            raise TypeError("member must be a Member object")
        self.amount = amount
        if self.amount != member_object.membership.price:
            raise ValueError("Amount not matched")
        self.payment_id = payment_id
        self.member = member_object
        self.payment_method = payment_method
        self.status = status

    def display_info(self):
        print("========== PAYMENT DETAILS ==========")
        print(f"Payment ID        : {self.payment_id}")
        print(f"Member ID         : {self.member.member_id}")
        print(f"Amount            : {self.amount}")
        print(f"Payment Method    : {self.payment_method}")
        print(f"Status            : {self.status}")
        print(f"Membership Status : {self.process_payment()}")
        print("====================================")

    def process_payment(self):
        if self.status == "PAID":
           self.member.membership.membership_status = "ACTIVE"
           return "ACTIVE"
        else :
            self.member.membership.membership_status = "INACTIVE"
            return "INACTIVE"
    
    @property
    def payment_id(self):
        return self._payment_id

    @payment_id.setter
    def payment_id(self,_payment_id):
        if not isinstance(_payment_id,str):
            raise TypeError("Payment ID should be string")
        elif _payment_id.strip() == "":
            raise ValueError("payment ID is containing empty string")
        else:
            self._payment_id = _payment_id.strip()

    @property
    def member_id(self):
        return self._member_id

    @member_id.setter
    def member_id(self,_member_id):
        if not isinstance(_member_id,str):
            raise TypeError("member ID should be string")
        elif _member_id.strip() == "":
            raise ValueError("member ID is containing empty string")
        else:
            self._member_id = _member_id.strip()

    @property
    def payment_method(self):
        return self._payment_method

    @payment_method.setter
    def payment_method(self,_payment_method):
        if not isinstance(_payment_method,str):
            raise TypeError("Payment method should be string")
        elif _payment_method.strip() == "":
            raise ValueError("payment method is containing empty string")
        elif _payment_method.strip() not in ["UPI","CASH","CARD"]:
            raise ValueError("Enter correct Payment Method")
        else:
            self._payment_method = _payment_method.strip()

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self,_amount):
        if not isinstance(_amount,(int,float)) or isinstance(_amount,bool):
            raise TypeError("payment should be int or float")
        if _amount <= 0:
            raise ValueError( f"Amount should be above than 0 but your amount is : {_amount}")
        else:
            self._amount = _amount

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self,_status):
        if not isinstance(_status,str):
            raise TypeError("status is not in str type")
        elif _status.upper() not in ["PAID", "PENDING", "FAILED", "REFUNDED"]:
            raise ValueError("no status")
        else:
            self._status = _status.upper()

    def mark_as_paid(self):
        self.status = "Paid"

    def mark_as_failed(self):
        self.status = "Failed"

    def refund(self):
        if self.status == "PAID":
            self.status = "REFUNDED"
        else:
            raise ValueError("can't refund amount")

    def to_dict(self):
        return {
           "payment_id" : self.payment_id,
           "member_id" : self.member.member_id,
           "amount" : self.amount,
           "payment_method" : self.payment_method,
           "status" : self.status,
        }