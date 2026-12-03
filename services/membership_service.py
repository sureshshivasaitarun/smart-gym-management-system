from models.member import member
class membership_service:
    def renew_membership(self, member_obj):
        if member_obj is None:
            raise ValueError("Member object cannot be None")
        if not isinstance(member_obj,member):
            raise TypeError("Invalid Member Object ")
        if member_obj.membership is None:
            raise ValueError("Member has no membership")
        member_obj.membership.renewal()
        return member_obj.membership