from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, World!"

@app.route("/health")
def health():
    return "Health check passed!"
app.run(debug=True)