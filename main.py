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

gym_id = 1000
membership_data = [ ]
if __name__ == "__main__":
    while True:
        display()
        choice = str(input("Enter your choice: "))

        if choice == "1":
            print("===== YOU HAVE SELECTED choice 1 REGISTRATION =====")
            name = str(input("Enter your Name : "))
            age = int(input("Enter your Age : "))
            phone = int(input("Enter your Mobile Number : "))
            membership_type = str(input("Enter your Membership Type : "))
            gym_id += 1
            membership_data.append({ "name" : name,
                                    "age" : age,
                                    "phone" : phone,
                                    "membership_type" : membership_type,
                                    "gym_id" : gym_id
                                    })
        elif choice == "2":
            print("===== YOU HAVE SELECTED choice 2 VIEW ALL MEMBERS =====")
            print("---------------------------------------------------------------------------")
            print(f"NAME          AGE          PHONE          MEMBERSHIP          GYM_ID")
            print("--------------------------------------------------------------------------")
            if len(membership_data) == 0:
                print("But 0 Members Registered in GYM")
            else:
                for i in membership_data:
                    for key in i:
                        print(f"{i[key]}",end="           ")
                    print("\n--------------------------------------------------------------------------")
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
            print("===== YOU HAVE SELECTED choice 4 UPDATE MEMBER =====")

        elif choice == "5":
            print("===== YOU HAVE SELECTED choice 5 DELETE MEMBER =====")

        elif choice == "6":
            print("===== YOU HAVE SELECTED choice 6 SHOW ACTIVE MEMBERS =====")

        elif choice == "7":
            print("===== YOU HAVE SELECTED choice 7 SHOW GYM STATISTICS =====")

        elif choice == "8":
            print("Exiting Smart Gym...")
            break
        else:
            print("Invalid choice. Try again.")