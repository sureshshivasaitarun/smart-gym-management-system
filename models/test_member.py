from member import member
from membership import membership
from payment import payment
from datetime import date
from dateutil.relativedelta import relativedelta

membership1 = membership.create_plan(
    "M001", "MEM001", "BASIC"
)

member1 = member(
    "Tarun", 23, "9876543210", membership1
)

payment1 = payment(
    "P001", member1, 1000, "UPI", "pending", 
)

payment1.display_info()
# m1 = member("Sai",28,"7894521634","Basic")
# m2 = member("Tarun",25,"8897930035","Standard")
# m1.display_info()
# m2.display_info()
# print(m1.validate_phone("8897930034"))
# for i in range(15):
#     print(m1.generate_member_id())
# print(member.member_id)

# try:
#     ms1 = membership.create_plan("MS001","GYM1","standard")
#     ms1.display()
# except TypeError as e:
#     print(f"Type Error : {e}")
# except ValueError as e:
#     print(f"Value Error : {e}")
# except KeyError as e:
#     print(f"Key Error : {e}")

# p1 = payment("P001","M001",4800,"UPI","Paid")
# p1.display_info()
# p1.mark_as_failed()
# p1.display_info()
# p1 = payment("P101", "M101", 1500, "UPI", "Pending")
# p1.mark_as_paid()
# p1.mark_as_failed()
# p1.display_info()
# try:
#     p1 = payment("P101", "M101", 500, 1500, "Pending")
#     p1.display_info()
#     p1.mark_as_paid()
#     p1.display_info()
#     p1.refund()
#     p1.display_info()
# except TypeError as e:
#     print(f"Type error ! : {e}")
# except ValueError as e:
#     print(f"Value error ! : {e}")

# m1 = membership.create_plan("M001", "MEM001", "BASIC")

# old_end_date = m1.end_date

# m1.renewal()

# expected = old_end_date + relativedelta(months=m1.duration)

# assert m1.end_date == expected
# assert m1.membership_status == "ACTIVE"

# print("Active renewal passed!")

# m2 = membership.create_plan("M002", "MEM002", "BASIC")

# m2.end_date = date.today() - relativedelta(days=5)
# m2.membership_status = "ACTIVE"

# m2.renewal()

# expected = date.today() + relativedelta(months=m2.duration)

# assert m2.end_date == expected
# assert m2.membership_status == "ACTIVE"

# print("Expired renewal passed!")

# m3 = membership.create_plan("M003", "MEM003", "BASIC")

# m3.end_date = date.today() - relativedelta(days=1)
# m3.membership_status = "ACTIVE"

# m3.renewal()

# assert m3.membership_status == "ACTIVE"

# print("Status refresh passed!")