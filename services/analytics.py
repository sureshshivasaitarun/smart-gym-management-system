import json
with open("data/members.json", "r") as members_file:
    members = json.load(members_file)
with open("data/payments.json", "r") as payments_file:
    payments = json.load(payments_file)

class analytics:
    def total_members(self,members):
        self.members = members
        return len(self.members)
    def active_members(self,members):
        active_count = 0
        for mem in members:
            if mem["status"].upper() == "ACTIVE":
                active_count += 1
        return active_count
    def inactive_members(self,members):
        inactive_count = 0
        for mem in members:
            if mem["status"].upper() == "INACTIVE":
                inactive_count += 1
        return inactive_count
    
    
    def membership_distrubation(self, members):
        self.distribution = {"BASIC": 0, "STANDARD": 0, "PREMIUM": 0, "ELITE" : 0}
        for mem in members:
            plan_type = mem["membership_type"].upper()
            if plan_type in self.distribution:
                self.distribution[plan_type] += 1 
        return self.distribution

    def total_revenue(self,payments):
        total_revenue_payment = 0
        payments = payments
        for payment in payments:
            if payment["status"] == "PAID":
                total_revenue_payment += payment["amount"]
        return total_revenue_payment

    def revenue_by_payment_method(self, payments):
        revenue_by_payments_type = {"CASH": 0,"UPI": 0,"CARD": 0}
        for payment in payments:
            if payment["payment_method"] not in revenue_by_payments_type:
                raise KeyError("Payment method not Acceptable")
            if payment["status"] == "PAID" and payment["payment_method"] in revenue_by_payments_type:
                revenue_by_payments_type[payment["payment_method"]] += payment["amount"]
        return revenue_by_payments_type

    def payment_statistics(self, payments):
        payments_stats = {
            "total_payments": 0,
            "successful_payments": 0,
            "failed_payments": 0
        }
        for payment in payments:
            if payment["status"] == "PAID":
                payments_stats["successful_payments"] += 1
            elif payment["status"] == "FAILED":
                payments_stats["failed_payments"] += 1
            payments_stats["total_payments"] += 1
        return payments_stats
    
a1 = analytics()
print(a1.total_members(members))
print(a1.active_members(members))
print(a1.inactive_members(members))
print(a1.membership_distrubation(members))
print("Total Revenue is : ",a1.total_revenue(payments))
print("Total Revenue by Different Payment methods : ",a1.revenue_by_payment_method(payments))
print("Payment Statistics : ",a1.payment_statistics(payments))