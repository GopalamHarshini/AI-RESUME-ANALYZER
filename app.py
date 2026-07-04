from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    print("Method:", request.method)

    if request.method == "POST":
        print("POST Request Received")
        return "Form Submitted Successfully"

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)