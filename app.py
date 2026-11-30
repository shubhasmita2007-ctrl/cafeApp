from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return "welcome to cafe app"
@app.route('/index')
def login():
    return "login successful"

if __name__ == '__main__':
    app.run(debug=True)