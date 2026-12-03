from services.member_service import member_service
from services.membership_service import membership_service

member_service_obj = member_service()
membership_service_obj = membership_service()

# Test 1: Invalid object
try:
    membership_service_obj.renew_membership("INVALID")
except TypeError as e:
    print("Test 1 passed:", e)


# Test 2: None object
try:
    membership_service_obj.renew_membership(None)
except ValueError as e:
    print("Test 2 passed:", e)

# Test 3: Valid member without membership
member_obj = member_service_obj.register_member("Tarun", 23, "9876543210", "M001", "BASIC")
member_obj.membership = None
try:
    membership_service_obj.renew_membership(member_obj)
except ValueError as e:
    print("Test 3 passed:", e)

# Test 4: Successful renewal
member_obj = member_service_obj.register_member("Sai", 24, "9876543211", "M002", "BASIC")
try:
    renewed_membership = membership_service_obj.renew_membership(member_obj)

    print("Test 4 passed: Membership renewed successfully")
    print("Status:", renewed_membership.membership_status)
    print("End date:", renewed_membership.end_date)
except (ValueError, TypeError) as e:
    print("Test 4 failed:", e)
# from services.member_service import member_service
# from services.membership_service import membership_service

# member_service_obj = member_service()
# membership_service_obj = membership_service()

# member_obj = member_service_obj.register_member("Tarun", 23, "9876543210", "M001", "BASIC")
# try:
#     renewed_membership = membership_service_obj.renew_membership(member_obj)

#     print("Membership renewed successfully")
#     print("Status:", renewed_membership.membership_status)
#     print("End date:", renewed_membership.end_date)
# except (ValueError, TypeError) as e:
#     print("Renewal failed:", e)

# # member_obj = member_service_obj.register_member(
# #     "Tarun", 23, "9876543210", "M001", "BASIC"
# # )

# # member_obj.membership = None

# # try:
# #     membership_service_obj.renew_membership(member_obj)
# # except ValueError as e:
# #     print("Test 3 passed:", e)

# # # member_service_obj = member_service()
# # # membership_service_obj = membership_service()
# # # from models.member import member

# # # try: 
# # #     member_obj = member("Tarun", 23, "9876543210", "Basic")
# # #     membership_obj = membership_service_obj.renew_membership("INVALID")
# # #     print("Membership ID        :",membership_obj.member_id)
# # #     print("Membership Status    :",membership_obj.membership_status)
# # #     print("Membership IEnd Date :",membership_obj.end_date)
# # # except Exception as e:
# # #     print(e)
