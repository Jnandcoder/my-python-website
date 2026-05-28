from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    gender = request.form['gender']
    return f"<h2>Thanks {name}! We got your details ✅</h2>"

if __name__ == '__main__':
    app.run(debug=True)
    