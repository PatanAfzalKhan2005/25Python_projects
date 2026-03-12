from flask import Flask, request, redirect, render_template
from database import init_db, save_url, get_url
from shortener import generate_code

app = Flask(__name__)

init_db()


@app.route("/", methods=["GET", "POST"])
def index():

    short_url = None

    if request.method == "POST":

        long_url = request.form["url"]

        code = generate_code()

        save_url(long_url, code)

        short_url = request.host_url + code

    return render_template("index.html", short_url=short_url)


@app.route("/<code>")
def redirect_url(code):

    long_url = get_url(code)

    if long_url:
        return redirect(long_url)

    return "URL not found"


if __name__ == "__main__":
    app.run(debug=True)