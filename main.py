import json

def load_members():
    try:
        with open("data/members.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_members(members):
    with open("data/members.json", "w") as file:
        json.dump(members, file, indent=4)

def display():
    print("========== SMART GYM ==========")
    print("1. Register Member")
    print("2. View All Members")
    print("3. Search Member")
    print("4. Update Member")
    print("5. Delete Member")
    print("6. Show Active Members")
    print("7. Show Gym Statistics")
    print("8. Exit")
    print("==============================")

membership_data = load_members()

gym_id = min(
    (member["gym_id"] for member in membership_data),
    default=1000
)

if __name__ == "__main__":
    while True:
        display()
        choice = str(input("Enter your choice: "))

        if choice == "1":
            print("===== YOU HAVE SELECTED choice 1 REGISTRATION =====")
            name = str(input("Enter your Name : "))
            age = int(input("Enter your Age : "))
            phone = int(input("Enter your Mobile Number : "))
            membership_type = str(input("Enter your Membership Type : ")).lower()
            status = str(input("Enter your Status : ")).lower()
            gym_id += 1
            membership_data.append({ "name" : name,
                                    "age" : age,
                                    "phone" : phone,
                                    "membership_type" : membership_type,
                                    "gym_id" : gym_id,
                                    "status" : status
                                    })
            save_members(membership_data)
        elif choice == "2":
            print("===== YOU HAVE SELECTED choice 2 VIEW ALL MEMBERS =====")
            print("-----------------------------------------------------------------------------------------------")
            print(f"NAME          AGE          PHONE          MEMBERSHIP          GYM_ID          STATUS")
            print("-----------------------------------------------------------------------------------------------")
            if len(membership_data) == 0:
                print("But 0 Members Registered in GYM")
            else:
                for i in membership_data:
                    for key in i:
                        print(f"{i[key]}",end="           ")
                    print("\n-----------------------------------------------------------------------------------------------")
                print()

        elif choice == "3":
            print("===== YOU HAVE SELECTED choice 3 SEARCH MEMBER =====")
            found = input("Enter GYM_ID or Name : ")
            def found_member(membership_data1, found1):
                for dic in membership_data1:
                    for val in dic.values():
                        if found1 == str(val):
                            return dic
            result = found_member(membership_data, found)
            for key in result:
                print(f"{key.upper():<20} : {result[key]}")

        elif choice == "4":
            while True: 
                print("===== YOU HAVE SELECTED choice 4 UPDATE MEMBER =====")
                print()
                member_id = input("Enter Member ID : ")
                def found_member(membership_data1, found1):
                    for index in range(len(membership_data1)):
                        for val in membership_data1[index].values():
                            if found1 == str(val):
                                return membership_data1[index],index
                    return None
                result,index = found_member(membership_data, member_id)
                print()
                print("Member Found!")
                print("1. Update Name")
                print("2. Update Age")
                print("3. Update Phone")
                print("4. Update Membership Type")
                print("5. Update All Details")
                print("6. Back")
                option = int(input("Choose Option : "))
                if option == 1:
                    print("Current Name : ",result["name"])
                    new_name = input("Enter New Name : ")
                    result["name"] = new_name
                    save_members(membership_data)
                    # membership_data.insert(index,result)
                    # membership_data.pop(index + 1)
                    break
                elif option == 2:
                    print("Current Age : ",result["age"])
                    new_age = int(input("Enter New Age : "))
                    result["age"] = new_age
                    membership_data.insert(index,result)
                    membership_data.pop(index + 1)
                    save_members(membership_data)
                    break
                elif option == 3:
                    print("Current Phone : ",result["phone"])
                    new_phone = int(input("Enter New Phone : "))
                    result["phone"] = new_phone
                    # membership_data.insert(index,result)
                    # membership_data.pop(index + 1)
                    save_members(membership_data)
                    break
                elif option == 4:
                    print("Current Membership_Type : ",result["membership_type"])
                    new_membership_type = str(input("Enter New Membership_Type : ")).lower()
                    result["membership_type"] = new_membership_type
                    # membership_data.insert(index,result)
                    # membership_data.pop(index + 1)
                    save_members(membership_data)
                    break
                elif option == 5:
                    print("ALL Current Details: ",result.items())
                    new_name = str(input(f"Enter your NewName : "))
                    new_age = int(input(f"Enter your New Age : "))
                    new_phone = int(input(f"Enter your New Mobile Number : "))
                    new_membership_type = str(input(f"Enter your  New Membership Type : ")).lower()
                    result["name"] = new_name
                    result["age"] = new_age
                    result["phone"] = new_phone
                    result["membership_type"] = new_membership_type
                    membership_data.insert(index,result)
                    membership_data.pop(index + 1)
                    save_members(membership_data)
                    break
                elif option == 6:
                    break
                else:
                    print("Please Choose Correct Option")

        elif choice == "5":
            print("===== YOU HAVE SELECTED choice 5 DELETE MEMBER =====")
            member_id = int(input("Enter Member ID : "))
            def found_member(membership_data1,found1):
                for dic in membership_data1:
                    if found1 == dic["gym_id"]:
                        return dic
                return None
            result = found_member(membership_data,member_id)
            print()
            while True:
                if result == None:
                    print("Member not Found!")
                    break
                else:
                    print("Member Found!")
                    print()
                    print(result)
                    break
            for key,val in result.items():
                    print(f"{key.upper():<20} : {val}")
            print()
            confirm = input("Are you sure you want to delete this member? (yes/no): ").strip().lower()
            while True:
                if confirm == "yes":
                    membership_data.remove(result)
                    print("Member Deleted Sucessfully")
                    save_members(membership_data)
                    break
                elif confirm == "no":
                    print("Deletion Unsucessfully")
                    break
                else:
                    confirm = input("Please Select only yes/no : ").strip().lower()
        elif choice == "6":
            print("===== YOU HAVE SELECTED choice 6 SHOW ACTIVE MEMBERS =====")
            count = 0
            for dic in membership_data:
                if dic["status"] == "active":
                    print(dic)
                    count += 1
            if count == 0:
                print("No One is ACTIVE")
        elif choice == "7":
            print("===== YOU HAVE SELECTED choice 7 SHOW GYM STATISTICS =====")
            total_members = len(membership_data)
            print(f"Number of members who register : {total_members}")
            count = 0
            active_members = [count for dic in membership_data if dic["status"] == "active"]
            val = len(active_members) if active_members else 0
            print(f"Number of members with Active status : {val}")
            count = 0
            inactive_members = [count for dic in membership_data if dic["status"] == "inactive"]
            val = len(inactive_members) if inactive_members else 0
            print(f"Number of members with Inactive status : {val}")
            count = 0
            basic_members = [count for dic in membership_data if dic["membership_type"] == "basic"]
            val = len(basic_members) if basic_members else 0
            print(f"Number of members with Basic membership : {val}")
            count = 0
            standard_members = [count for dic in membership_data if dic["membership_type"] == "standard"]
            val = len(standard_members) if standard_members else 0
            print(f"Number of members with Standard membership : {val}")
            count = 0
            premium_members = [count for dic in membership_data if dic["membership_type"] == "premium"]
            val = len(premium_members) if premium_members else 0
            print(f"Number of members with Premium membership : {val}")
            count = 0
            elite_members = [count for dic in membership_data if dic["membership_type"] == "elite"]
            val = len(elite_members) if elite_members else 0
            print(f"Number of members with Elite membership : {val}")
            # statistics = ["active","inactive","basic","standard","premium","elite"]
        elif choice == "8":
            print("Exiting Smart Gym...")
            break
        else:
            print("Invalid choice. Try again.")