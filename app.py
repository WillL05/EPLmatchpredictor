from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    team1_emblem = None
    team2_emblem = None
    return render_template('index.html')
