from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

@app.route('/')
def base():
    return render_template('base.html')

@app.route('/cadastro/')
def cadastro():
    return render_template('cadastro.html')


@app.route('/login/')
def login():
    return render_template('login.html')


if __name__ == '__main__':
    app.run(debug=True)