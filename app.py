from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>DevOps Lab Live!</h1><p>Deployed via GitHub Actions + Docker + Azure.</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
