from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

# ---- IMPORTANT FOR VERCEL ----
# This function allows Vercel to run your Flask app
def handler(event, context):
    return app(event, context)
