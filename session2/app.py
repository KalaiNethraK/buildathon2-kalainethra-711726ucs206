from flask import Flask, redirect, render_template, request

app = Flask(__name__)
messages = []  # stores guestbook entries while the server runs


@app.route("/")
def home():
    # Shows index.html and sends the messages list to it
    return render_template("index.html", messages=messages)


@app.route("/about")
def about():
    return "<h1>About</h1><p>Made at Buildathon 2</p><a href='/'>Home</a>"


@app.route("/hello/<name>")
def hello(name):
    # <name> grabs whatever is in the URL, e.g. /hello/Priya
    return f"<h1>Hello, {name}! 👋</h1><a href='/'>Home</a>"


@app.route("/sign", methods=["POST"])
def sign():
    # Reads the form boxes, saves to messages, and goes back home
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()
    if name and message:
        messages.append({"name": name, "message": message})
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True, port=8000)