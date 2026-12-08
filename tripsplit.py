# Group trip expense sharing

def rs_to_paise(rs):
    return int(round(float(rs) * 100))

def paise_to_rs(p):
    return p / 100

def calculate_hisab(people, kharcha_list):
    hisab = {}
    for p in people:
        hisab[p] = 0
    for k in kharcha_list:
        total = rs_to_paise(k["amount"])
        hisab[k["paid_by"]] += total
        log = k["bata"]
        ek_ka = total // len(log)
        bacha_hua = total - (ek_ka * len(log))
        for idx, p in enumerate(log):
            if idx == len(log) - 1:
                hisab[p] -= ek_ka + bacha_hua
            else:
                hisab[p] -= ek_ka
    return hisab

def settle_karo(hisab):
    lene_wale = sorted([[p, v] for p, v in hisab.items() if v > 0], key=lambda x: -x[1])
    dene_wale = sorted([[p, -v] for p, v in hisab.items() if v < 0], key=lambda x: -x[1])
    result = []
    i = 0
    j = 0
    while i < len(dene_wale) and j < len(lene_wale):
        kitna = min(dene_wale[i][1], lene_wale[j][1])
        result.append((dene_wale[i][0], lene_wale[j][0], kitna))
        dene_wale[i][1] -= kitna
        lene_wale[j][1] -= kitna
        if dene_wale[i][1] == 0:
            i += 1
        if lene_wale[j][1] == 0:
            j += 1
    return result

def is_valid_name(name):
    name = name.strip()
    if len(name) == 0 or len(name) > 20:
        return False
    for ch in name:
        if not (ch.isalpha() or ch == " "):
            return False
    return True

people = ["Aarav", "Neha", "Rohan"]
joined_on = {"Aarav": 1, "Neha": 4, "Rohan": 1}
kharcha_list = [
    {"day": 2, "name": "Dinner Jaipur", "amount": 900, "paid_by": "Aarav", "bata": ["Aarav", "Rohan"]},
    {"day": 4, "name": "Cab Udaipur", "amount": 1200, "paid_by": "Neha", "bata": ["Aarav", "Neha", "Rohan"]},
]

while True:
    print("\n--- TripSplit - Rajasthan Trip ---")
    print("1. Add New Member")
    print("2. Add New Expense")
    print("3. Update or Delete Expense")
    print("4. View All Details")
    print("5. View Settlement")
    print("6. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        new_name = input("Enter member name: ")
        if not is_valid_name(new_name):
            print("Invalid name. Please use only letters.")
            continue
        day = int(input("Enter joining day: "))
        people.append(new_name.strip())
        joined_on[new_name.strip()] = day
        print(new_name, "has been added from Day", day)
    elif choice == "2":
        day = int(input("Enter day: "))
        naam = input("Enter expense title: ")
        paisa = float(input("Enter amount in Rs: "))
        if paisa <= 0:
            print("Amount must be greater than 0.")
            continue
        print("Members:", people)
        kisne_diya = input("Who paid? ")
        allowed = [p for p in people if joined_on.get(p, 1) <= day]
        print("Eligible members for Day", day, ":", allowed)
        baat = input("Split between (comma separated, leave empty for all eligible): ")
        final_list = allowed if baat.strip() == "" else [x.strip() for x in baat.split(",")]
        kharcha_list.append({"day": day, "name": naam, "amount": paisa, "paid_by": kisne_diya, "bata": final_list})
        print("Expense added successfully.")
    elif choice == "3":
        for i, k in enumerate(kharcha_list):
            print(i, "-", k["day"], k["name"], k["amount"], k["paid_by"])
        num = int(input("Enter expense number to update or delete: "))
        kaam = input("Enter 'u' for Update and 'd' for Delete: ")
        if kaam == "d":
            kharcha_list.pop(num)
            print("Expense deleted successfully.")
        else:
            kharcha_list[num]["amount"] = float(input("Enter new amount: "))
            kharcha_list[num]["name"] = input("Enter new title: ")
            print("Expense updated successfully.")
    elif choice == "4":
        print("Members:", people)
        for k in kharcha_list:
            print(k)
    elif choice == "5":
        hisab = calculate_hisab(people, kharcha_list)
        print("\nFinal Balance:")
        for p in people:
            print(p, ":", paise_to_rs(hisab[p]))
        print("\nSettlement Details:")
        for d, c, amt in settle_karo(hisab):
            print(d, "will pay Rs.", paise_to_rs(amt), "to", c)
    elif choice == "6":
        print("Thank you. Trip completed.")
        break
    else:
        print("Invalid choice. Please try again.")
