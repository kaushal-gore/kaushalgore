import os
from flask import Flask, render_template, request

app = Flask(__name__)

# Customize her default name here:
DEFAULT_HER_NAME = "Adiiii"


@app.route("/")
def home():
    # Allows overriding via URL query param too, e.g., https://your-link.onrender.com/?name=Sophia
    her_name = request.args.get("name", DEFAULT_HER_NAME).strip() or DEFAULT_HER_NAME
    return render_template("index.html", her_name=her_name)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)