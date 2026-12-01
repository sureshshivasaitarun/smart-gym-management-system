from datetime import date
from dateutil.relativedelta import relativedelta
class membership:
    def __init__(self,membership_id,member_id,plan_name,duration,price):
        self.membership_id = membership_id
        self.member_id = member_id
        self.plan_name = plan_name
        self.duration = duration
        self.price = price
        self.start_date = date.today()
        self.end_date = self.start_date + relativedelta(months = duration)
        self.membership_status = "ACTIVE"
    def display(self):
        self.check_expiry()
        print("======== MEMBERSHIP DETAILS ========")
        print(f"Membership ID    : {self.membership_id}")
        print(f"Member ID        : {self.member_id}")
        print(f"Plan             : {self.plan_name}")
        print(f"Duration         : {self.duration} month")
        print(f"Price            : ${self.price}")
        print(f"Start Date       : {self.start_date}")
        print(f"End Date         : {self.end_date}")
        print(f"Membership Status: {self.membership_status}")
        print("====================================")

    def check_expiry(self):
        if date.today() < self.end_date:
            self.membership_status = "ACTIVE"
        else:
            self.membership_status = "EXPIRED"

    def renewal(self):
        self.check_expiry()
        if self.membership_status == "ACTIVE":
            self.end_date = self.end_date + relativedelta(months = self.duration)
        elif self.membership_status == "EXPIRED":
            self.end_date = date.today() + relativedelta(months = self.duration)
            self.membership_status = "ACTIVE"
            self.start_date = date.today()

    @property
    def membership_id(self):
        return self._membership_id
    @membership_id.setter
    def membership_id(self,_membership_id):
        if not isinstance(_membership_id,str):
            raise TypeError("type error ok")
        elif _membership_id.strip() == "":
            raise ValueError("Must not be empty or whitespace")
        else:
            self._membership_id = _membership_id.strip()

    @property
    def member_id(self):
        return self._member_id
    @member_id.setter
    def member_id(self,_member_id):
        if not isinstance(_member_id,str):
            raise TypeError("type error ok")
        elif _member_id.strip() == "":
            raise ValueError("Must not be empty or whitespace")
        else:
            self._member_id = _member_id.strip()

    @property
    def plan_name(self):
        return self._plan_name
    @plan_name.setter
    def plan_name(self,_plan_name):
        if not isinstance(_plan_name,str):
            raise TypeError("type error ok")
        elif _plan_name.strip() == "":
            raise ValueError("Must not be empty or whitespace") 
        else:
            self._plan_name = _plan_name.strip()

    @property
    def duration(self):
        return self._duration
    @duration.setter
    def duration(self,_duration):
        if not isinstance(_duration,int) or isinstance(_duration,bool):
            raise TypeError("Duration type should be int")
        elif _duration <= 0:
            raise ValueError(" Duration must be greater than 0")
        else:
            self._duration =_duration

    @property
    def price(self):
        return self._price
    
    @price.setter
    def price(self,_price):
        if not isinstance(_price,(int,float)) or isinstance(_price,bool):
            raise TypeError("price should be integer or float")
        elif _price <= 0:
            raise ValueError("price should be greater than 0")
        else:
            self._price = _price

    plans = {
                "BASIC": {
                    "duration": 1,
                    "price": 1000
                },
                "STANDARD": {
                    "duration": 3,
                    "price": 2700
                },
                "PREMIUM": {
                    "duration": 6,
                    "price": 4800
                }
            }
    @classmethod
    def create_plan(cls,membership_id,member_id,plan):
        if not isinstance(plan,str):
            raise TypeError("plan should be in str format")
        elif plan.upper().strip() not in cls.plans:
            raise ValueError("This Plan not Exists")
        else:
            plan_details = cls.plans[plan.upper()]
            return cls(membership_id, member_id, plan.upper(), plan_details["duration"], plan_details["price"])
