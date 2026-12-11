import json
class payment_storage:
    def save_payment(self, payment_obj):
        try:
            with open("data/payments.json", "r") as file:
                payments = json.load(file)
        except FileNotFoundError:
            payments = []
        except json.JSONDecodeError:
            payments = []
        if not any(payment["payment_id"] == payment_obj.payment_id for payment in payments):
            payments.append(payment_obj.to_dict())
        else:
            print("Cant Add Payment Details Bcz Payment Id already Exists")
        self.save_payments(payments)
    def save_payments(self,payment_obj):
        with open("data/payments.json", "w") as file:
            json.dump(payment_obj, file, indent=4)