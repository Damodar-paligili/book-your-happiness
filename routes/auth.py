from flask import Blueprint, render_template, request

auth = Blueprint("auth", __name__)

@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        full_name = request.form["full_name"]
        email = request.form["email"]
        phone = request.form["phone"]
        password = request.form["password"]

        print(full_name)
        print(email)
        print(phone)
        print(password)

    return render_template("register.html")