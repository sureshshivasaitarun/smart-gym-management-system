from .membership import membership
class member:
    member_id = 0
    def __init__(self, name, age, phone, membership_object, is_active = True):
            if membership_object is not None and not isinstance(membership_object,membership):
                raise TypeError("membership must be a Membership object")
            self.validate_phone(phone)
            self.member_id = self.generate_member_id()
            self.name = name
            self.age = age
            self.phone = phone
            self.membership = membership_object
            self.is_active = is_active
            print("Member Registered")
    def display_info(self):
        print("========== MEMBER DETAILS ==========")
        print(f"Member ID        : {self.member_id}")
        print(f"Name             : {self.name}")
        print(f"Age              : {self.age}")
        print(f"Phone            : {self.phone}")
        print(f"Status           : {self.is_active}")
        self.membership.display()
        print("====================================")
    def activate(self):
        self.is_active = True
        print(f"{self._name} membership activated")
    def deactivate(self):
        self.is_active = False
        print(f"{self._name} membership deactivated")
    def update_name(self,uname):
        self._name = uname
        print("Name Updated your New Name is : {self.name}")

    @property    
    def age(self):
        return self._age
        
    @age.setter
    def age(self,_age):
        if isinstance(_age,bool) or not isinstance(_age,int):
            raise TypeError("age should be integer")
        elif _age < 16:
            raise ValueError("age should be in positive and greater than 15")
        else:
            self._age = _age

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self,_name):
        if not isinstance(_name,str):
            raise TypeError("Name should be in string format")
        elif _name.strip() == "":
            raise ValueError("Name Should be char value not empty string")
        else:
            self._name = _name.strip()

    @classmethod
    def generate_member_id(cls):
        cls.member_id += 1
        return f"GYM{cls.member_id:03d}"

    @staticmethod
    def validate_phone(phone):
        if not isinstance(phone, str):
            raise TypeError("Enter proper value type")
        elif not phone.isdigit():
            raise ValueError("Phone number must contain only digits")
        elif len(phone) != 10:
            raise ValueError("Phone number must contain exactly 10 digits")
        else:
            return True