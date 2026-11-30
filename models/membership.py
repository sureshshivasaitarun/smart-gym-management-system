class membership:
    def __init__(self,membership_id,plan_name,duration,price):
        self.membership_id = membership_id
        self.plan_name = plan_name
        self.duration = duration
        self.price = price
    def display(self):
        print(self.membership_id)
        print(self.plan_name)
        print(self.duration)
        print(self.price)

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
                "basic": {
                    "duration": 1,
                    "price": 1000
                },
                "standard": {
                    "duration": 3,
                    "price": 2700
                },
                "premium": {
                    "duration": 6,
                    "price": 4800
                }
            }
    @classmethod
    def create_plan(cls,membership_id,plan):
        plan_details = cls.plans[plan]
        if plan in cls.plans:
            return cls(membership_id, plan, plan_details["duration"], plan_details["price"])
