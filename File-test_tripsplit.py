from tripsplit import calculate_hisab, rs_to_paise

def test_paise_rounding():
    people = ["A", "B", "C"]
    kharcha = [{"day": 1, "name": "Test", "amount": 100, "paid_by": "A", "bata": ["A", "B", "C"]}]
    hisab = calculate_hisab(people, kharcha)
    total = sum(hisab.values())
    assert total == 0
    print("Rounding test passed - total is 0, no paisa lost")

def test_late_joiner():
    people = ["Aarav", "Neha"]
    kharcha = [{"day": 2, "name": "Dinner", "amount": 900, "paid_by": "Aarav", "bata": ["Aarav"]}]
    hisab = calculate_hisab(people, kharcha)
    assert hisab["Neha"] == 0
    print("Late Joiner test passed - Neha paid 0 for Day 2 expense")

if __name__ == "__main__":
    test_paise_rounding()
    test_late_joiner()
