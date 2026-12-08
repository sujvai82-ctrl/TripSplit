from flask import Flask
from tripsplit import calculate_hisab, settle_karo, paise_to_rs

app = Flask(__name__)

people = ["Aarav", "Neha", "Rohan"]
kharcha_list = [
    {"day": 2, "name": "Dinner Jaipur", "amount": 900, "paid_by": "Aarav", "bata": ["Aarav", "Rohan"]},
    {"day": 4, "name": "Cab Udaipur", "amount": 1200, "paid_by": "Neha", "bata": ["Aarav", "Neha", "Rohan"]},
]

@app.route("/")
def home():
    hisab = calculate_hisab(people, kharcha_list)
    settlement = settle_karo(hisab)
    html = "<h1>TripSplit - Rajasthan Trip</h1><h2>Final Balance</h2>"
    for p in people:
        html += f"<p>{p}: Rs. {paise_to_rs(hisab[p])}</p>"
    html += "<h2>Settlement</h2>"
    for d, c, amt in settlement:
        html += f"<p>{d} will pay Rs. {paise_to_rs(amt)} to {c}</p>"
    html += "<p>Features: Late Joiner, Paise Rounding, Minimum Settlement</p>"
    return html

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
