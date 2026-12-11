from services.member_service import member_service
from services.membership_service import membership_service
from services.payment_service import payment_service
from storage.payment_storage import payment_storage
# Initialize services
member_service_obj = member_service()
payment_service_obj = payment_service()
membership_service_obj = membership_service()

# 1. Register members
member_obj = member_service_obj.register_member("Tarun", 23, "9876543210", "M001", "BASIC")
member_obj2 = member_service_obj.register_member("Sai", 24, "9876543211", "M002", "BASIC")
print("\n--- Member Registration ---")
print("Member 1:", member_obj.member_id)
print("Plan:", member_obj.membership.plan_name)

# Simulate a member without membership
member_obj2.membership = None

# 2. Payment processing
print("\n--- Payment Processing ---")

try:
    payment_obj = payment_service_obj.process_payment("P002", member_obj, 1000, "CASH")
    print("Payment ID:", payment_obj.payment_id)
    print("Payment status:", payment_obj.status)
    print("Membership status:", member_obj.membership.membership_status)
    print(payment_obj.to_dict())

except (ValueError, TypeError) as e:
    print("Payment Failed:", e)

# 3. Payment failure test
print("\n--- Invalid Payment Test ---")
try:
    payment_service_obj.process_payment("P002", member_obj2, 1000, "CASH")
except (ValueError, TypeError) as e:
    print("Payment Failed:", e)

# 4. Membership renewal
print("\n--- Membership Renewal ---")
try:
    renewed_membership = membership_service_obj.renew_membership(member_obj)

    print("Membership renewed successfully")
    print("Status:", renewed_membership.membership_status)
    print("End date:", renewed_membership.end_date)

except (ValueError, TypeError) as e:
    print("Renewal Failed:", e)

# storage = payment_storage()
# storage.save_payment(payment_obj)

# from services.member_service import member_service
# from services.membership_service import membership_service
# from services.payment_service import payment_service

# member_service_obj = member_service()
# payment_service_obj = payment_service()
# membership_service_obj = membership_service()

# member_obj = member_service_obj.register_member(
#     "Tarun", 23, "9876543210", "M001", "BASIC"
# )
# member_obj2 = member_service_obj.register_member(
#     "Sai", 24, "9876543211", "M002", "BASIC"
# )
# member_obj2.membership = None
# print(member_obj.member_id)
# print(member_obj.membership.plan_name)

# try:
#     payment_obj = payment_service_obj.process_payment(
#         "P001", member_obj, 1000, "CASH"
#     )
#     payment_service_obj.process_payment(
#         "P002", member_obj2, 1000, "CASH"
#     )
#     print("Payment status:",payment_obj.status)
#     print("Membership status:",member_obj.membership.membership_status)
# except (ValueError,TypeError) as e:
#      print(f"Payment Failed: {e}")
# renewed_membership = membership_service_obj.renew_membership(member_obj)
# print(renewed_membership.membership_status)
# print(renewed_membership.end_date)