from member import member
from membership import membership
from payment import payment


# m1 = member("Sai",28,"7894521634","Basic")
# m2 = member("Tarun",25,"8897930035","Standard")
# m1.display_info()
# m2.display_info()
# print(m1.validate_phone("8897930034"))
# for i in range(15):
#     print(m1.generate_member_id())
# print(member.member_id)


# ms1 = membership.create_plan("GYM1","standard")
# ms1.display()

# p1 = payment("P001","M001",4800,"UPI","Paid")
# p1.display_info()
# p1.mark_as_failed()
# p1.display_info()
# p1 = payment("P101", "M101", 1500, "UPI", "Pending")
# p1.mark_as_paid()
# p1.mark_as_failed()
# p1.display_info()
try:
    p1 = payment("P101", "M101", 500, 1500, "Pending")
    p1.display_info()
    p1.mark_as_paid()
    p1.display_info()
    p1.refund()
    p1.display_info()
except TypeError as e:
    print(f"Type error ! : {e}")
except ValueError as e:
    print(f"Value error ! : {e}")