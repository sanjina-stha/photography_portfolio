from flask import Flask, render_template, request, redirect, url_for, flash
from flask_wtf import FlaskForm
from flask_wtf.csrf import CSRFProtect
from wtforms import StringField, PasswordField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, Length, EqualTo
from werkzeug.security import generate_password_hash, check_password_hash
import mysql.connector

app = Flask(__name__)

# SECRET KEY (Required for CSRF)
app.config["SECRET_KEY"] = "dev-secret-key-12345"
csrf = CSRFProtect(app)

# DATABASE CONNECTION 
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",  
        database="photography_portfolio"
    )

#FORMS 
class SignupForm(FlaskForm):
    username = StringField(
        "Username", validators=[DataRequired(), Length(min=4, max=25)]
    )
    email = StringField("Email Address", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo("password", message="Passwords must match"),
        ],
    )
    submit = SubmitField("Signup")


class LoginForm(FlaskForm):
    username_or_email = StringField("Username or Email", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")


class ContactForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    message = TextAreaField("Message", validators=[DataRequired()])
    submit = SubmitField("Send")

# ROUTES 
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/gallery")
def gallery():
    return render_template("gallery.html")


#  SIGNUP 
@app.route("/signup", methods=["GET", "POST"])
def signup():
    form = SignupForm()
    if form.validate_on_submit():
        username = form.username.data
        email = form.email.data
        password_hash = generate_password_hash(form.password.data)
        confirm_password_hash = generate_password_hash(form.confirm_password.data)

        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (username, email, password, confirm_password) VALUES (%s, %s, %s, %s)",
                (username, email, password_hash, confirm_password_hash),
            )
            conn.commit()
            cursor.close()
            conn.close()

            flash("Signup successful! Please login.", "success")
            return redirect(url_for("login"))

        except mysql.connector.Error as err:
            return f"Database Error: {err}"

    return render_template("signup.html", form=form)


#LOGIN -
@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        username_or_email = form.username_or_email.data
        password = form.password.data

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM users WHERE username = %s OR email = %s",
            (username_or_email, username_or_email),
        )
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user and check_password_hash(user[3], password):  
            flash(f"Welcome back, {user[1]}!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid credentials!", "danger")

    return render_template("login.html", form=form)


# DASHBOARD 
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


#  CONTACT 
@app.route("/contact", methods=["GET", "POST"])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        email = form.email.data
        message = form.message.data

        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO contact (email, message) VALUES (%s, %s)",
                (email, message)
            )
            conn.commit()
            cursor.close()
            conn.close()

            flash("Message sent successfully!", "success")
            return redirect(url_for("contact"))

        except mysql.connector.Error as err:
            return f"Database Error: {err}"

    return render_template("contact.html", form=form)



if __name__ == "__main__":
    app.run(debug=True, port=8000)