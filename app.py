# This code is from https://github.com/LondheShubham153/flask-app-ecs/tree/main
# Flask_App 5
# Hello Dosto
# I am fine
from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def hello_world():
    return render_template('index.html')


@app.route('/health')
def health():
    return 'Server is up and running'
