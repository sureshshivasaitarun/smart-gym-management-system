# from models.member import member
from .member_service import member_service
from .membership_service import membership_service

member_service_obj = member_service()
membership_service_obj = membership_service()
from models.member import member

try: 
    member_obj = member("Tarun", 23, "9876543210", None)
    membership_obj = membership_service_obj.renew_membership(member_obj)
    print("Membership ID        :",membership_obj.member_id)
    print("Membership Status    :",membership_obj.membership_status)
    print("Membership IEnd Date :",membership_obj.end_date)
except Exception as e:
    print(e)