from flask import Flask, render_template, request, redirect, url_for
from database.utility import getFruits

app = Flask(__name__)

# Home page
@app.route('/')
def home():
    return render_template('home.html')

# Login page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # temporary logic (just to avoid error)
        return redirect(url_for('fruits'))

    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        # temporary print (testing kosam)
        print(username, email, password)

        return redirect(url_for('login'))

    return render_template('register.html')


@app.route('/fruits', methods=['GET', 'POST'])
def fruits():
    search_fruit = None

    if request.method == 'POST':
        # form nundi search
        search_fruit = request.form.get('fruitname')
    else:
        # URL nundi search (?fruitname=apple)
        search_fruit = request.args.get('fruitname')

    fruits = getFruits(fruitname=search_fruit)
    return render_template('fruits.html', fruits=fruits)


if __name__ == "__main__":
    app.run(debug=True, port=5005)