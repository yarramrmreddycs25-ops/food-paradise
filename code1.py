from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

# --------------------
# HOME PAGE
# --------------------
@app.route('/')
def home():
    return render_template('index.html')


# --------------------
# ABOUT PAGE
# --------------------
@app.route('/about')
def about():
    return render_template('about.html')


# --------------------
# MENU PAGE
# --------------------
@app.route('/menu')
def menu():
    return render_template('menu.html')


# --------------------
# CONTACT PAGE
# --------------------
@app.route('/contact')
def contact():
    return render_template('contact.html')


# --------------------
# TABLE BOOKING PAGE
# --------------------
@app.route('/booking', methods=['GET', 'POST'])
def booking():

    message = ""

    if request.method == 'POST':

        name = request.form['name']
        people = request.form['people']
        date = request.form['date']

        selected_date = datetime.strptime(date, "%Y-%m-%d").date()
        today = datetime.today().date()

        # Prevent past date booking
        if selected_date < today:
            message = "❌ Past dates cannot be booked."
        else:
            message = (
                f"✅ Thank you {name}! "
                f"Your table for {people} people on {date} has been reserved."
            )

    return render_template('booking.html', message=message)


# --------------------
# FOOD RECOMMENDATION
# --------------------
@app.route('/recommendation', methods=['GET', 'POST'])
def recommendation():

    food = []

    if request.method == 'POST':

        mood = request.form['mood']

        recommendations = {

            "happy": [
                "Pizza 🍕",
                "Burger 🍔",
                "Ice Cream 🍨",
                "Mojito 🥤"
            ],

            "sad": [
                "Chocolate Cake 🍰",
                "Brownie 🍫",
                "Coffee ☕",
                "Donut 🍩"
            ],

            "tired": [
                "Dosa 🥞",
                "Sandwich 🥪",
                "Tea 🍵",
                "Fresh Juice 🧃"
            ],

            "hungry": [
                "Chicken Biryani 🍛",
                "Fried Rice 🍚",
                "Noodles 🍜",
                "Paneer Curry 🍲"
            ]
        }

        food = recommendations.get(mood, [])

    return render_template(
        'recommendation.html',
        food=food
    )


# --------------------
# RUN APPLICATION
# --------------------
if __name__ == '__main__':
    app.run(debug=True)