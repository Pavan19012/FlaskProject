from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    name = "Pavan"

    message = "Welcome to my first Flask Website 🚀"

    return render_template(
        "index.html",
        username=name,
        msg=message
    )

if __name__ == "__main__":
    app.run(debug=True)