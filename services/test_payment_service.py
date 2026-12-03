from services.member_service import member_service
from services.payment_service import payment_service
from models.member import member

member_service_obj = member_service()
payment_service_obj = payment_service()

# member_obj = member("Tarun", 23, "9876543210", None) 
member_obj = member_service_obj.register_member( "Tarun", 23, "9876543210", "M001", "BASIC")
try:
    payment_obj = payment_service_obj.process_payment(  "P001", member_obj, 1000, "CASH")
    print(payment_obj.payment_id)
    print(payment_obj.member.member_id)
    print(payment_obj.amount)
    print(payment_obj.status)
    print(payment_obj.member.membership.membership_status)
except ValueError as e:
    print(f"Payment Failed : ",e)


