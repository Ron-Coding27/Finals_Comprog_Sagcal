from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "ren04secret"

# HOME
@app.route('/')
def home():
    return render_template('home.html')

# ABOUT
@app.route('/about')
def about():
    return render_template('about.html')

# REGISTER
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':
        return redirect(url_for('login'))

    return render_template('register.html')

# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form.get('email')

        session['user'] = email

        return redirect(url_for('dashboard'))

    return render_template('login.html')

# DASHBOARD
@app.route('/dashboard')
def dashboard():

    if 'user' not in session:
        return redirect(url_for('login'))

    stats = {
        "count": 50530,
        "mean": 1307.68,
        "median": 825.84,
        "std": 1312.46,
        "variance": 1722550.00,
        "minimum": -2.47,
        "maximum": 3618.73
    }

    return render_template(
        'dashboard.html',
        stats=stats
    )

# LOGOUT
@app.route('/logout')
def logout():

    session.pop('user', None)

    return render_template('logout.html')

if __name__ == '__main__':
    app.run(debug=True)