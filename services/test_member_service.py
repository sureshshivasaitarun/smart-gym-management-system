from services.member_service import member_service

service = member_service()
new_member = service.register_member(
    "Tarun", 23, "9876543210", "M001", "BASIC"
)

print("Member ID           :", new_member.member_id)
print("Name                :",new_member.name)
print("Membership Member ID:", new_member.membership.member_id)
print("Membership ID       :",new_member.membership.membership_id)
print("Plan                :", new_member.membership.plan_name)
print("Price               :",new_member.membership.price)
assert new_member.member_id == new_member.membership.member_id

print("Registration test passed!")