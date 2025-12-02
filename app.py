from flask import Flask, request, render_template
from checker import darkweb_exposure_checker

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        email = request.form["email"]
        password = request.form.get("password", "")

        result = darkweb_exposure_checker(email, password=password)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
