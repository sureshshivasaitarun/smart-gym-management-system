from services.analytics import analytics
import json
with open("data/members.json", "r") as members_file:
    members = json.load(members_file)
with open("data/payments.json", "r") as payments_file:
    payments = json.load(payments_file)


a1 = analytics()
print(a1.total_members(members))
print(a1.active_members(members))
print(a1.inactive_members(members))
print(a1.membership_distrubation(members))
print("Total Revenue is : ",a1.total_revenue(payments))
print("Total Revenue by Different Payment methods : ",a1.revenue_by_payment_method(payments))
print("Payment Statistics : ",a1.payment_statistics(payments))