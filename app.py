from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return "welcome to cafe app"
@app.route('/index')
def login():
    return "login successful"
@app.route('/order')
def order():
    return "order placed successfully"
@app.route('/alerts')
def alerts():
    return "alert sent successfully"

if __name__ == '__main__':
    app.run(debug=True)