from models.member import member
from models.membership import membership
class member_service:
    
    def register_member(self, name, age, phone, membership_id, plan):
        member_obj = member(name,age,phone,None)
        member_id = member_obj.member_id
        membership_obj = membership.create_plan(membership_id, member_id , plan)
        member_obj.membership = membership_obj
        return member_obj