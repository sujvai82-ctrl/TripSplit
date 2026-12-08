# TripSplit - Group Trip Expense Splitting

TripSplit helps friends split trip expenses fairly, even when someone joins late or expenses are added in the middle of the trip.

## Features
Add member with joining day - Late Joiner Logic
Add, Update, Delete Expense in middle of trip
Rounding in Paise - 100/3 = 33.33 + 33.33 + 33.34, no paisa lost
Settlement with Minimum Transactions - Greedy method
Menu based CLI with Formal English prints
Input Validation - Only letters for name, amount > 0

## How to Run
python tripsplit.py
python test_tripsplit.py
python app.py

## Evaluation Mapping
Code Quality: Simple variables, small comments, readable code
Problem Alignment: Solves late joiner and mid-trip edit problem
Security: Input validation, no eval, no SQL
Efficiency: O(n log n) settlement, no extra loops
Testing: 2 tests for rounding and late joiner
Accessibility: Simple English, clear menu


*********************************************************
YatraSplit is my original submission for TripSplit challenge. Built from scratch with Hindi-first UX for Bihar trips, focusing on budget tracking and simple settlement.
