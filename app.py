from flask import Flask, session, request, redirect, url_for, render_template
from cs50 import SQL
from flask_session import Session
from werkzeug.security import generate_password_hash, check_password_hash
import os
import helpers

app = Flask(__name__)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

db = SQL("sqlite:///recipe_scaler.db")

# Register
@app.route("/register", methods=["GET", "POST"])
def register():
    session.clear()
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirm_password")

        if not username or not password or not confirmation:
            return "must provide all fields", 400

        if password != confirmation:
            return "passwords do not match", 400

        rows = db.execute("SELECT * FROM users WHERE username = ?", username)
        if len(rows) > 0:
            return "username already taken", 400

        hashed = generate_password_hash(password)
        new_user_id = db.execute(
            "INSERT INTO users (username, hash) VALUES (?, ?)", username, hashed
        )

        session["user_id"] = new_user_id
        return redirect(url_for("index"))

    return render_template("register.html")

# Login
@app.route("/login", methods=["GET", "POST"])
def login():
    session.clear()
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if not username or not password:
            return "must provide username and password", 400

        rows = db.execute("SELECT * FROM users WHERE username = ?", username)
        if len(rows) != 1:
            return "invalid username and/or password", 400

        if not check_password_hash(rows[0]["hash"], password):
            return "invalid username and/or password", 400

        session["user_id"] = rows[0]["id"]
        return redirect(url_for("index"))

    return render_template("login.html")

#  Logout
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/")
def index():
    if "user_id" not in session:
        return redirect(url_for("login"))
    my_recipes=db.execute("select * from recipes where user_id=?",session["user_id"])
    return render_template("index.html", my_recipes=my_recipes)

@app.route("/add", methods=["GET", "POST"])
def add():
    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        text = request.form.get("ingredients_raw")
        title = request.form.get("title")
        base_serving = request.form.get("base_servings")

        if not text or not title or not base_serving:
            return "Required field", 400

        try:
            base_serving = float(base_serving)
            if base_serving <= 0:
                return "Base servings must be greater than zero", 400
        except ValueError:
            return "Base servings must be a valid number", 400

        db.execute(
            "INSERT INTO recipes (user_id, ingredients_raw, title, base_servings) VALUES (?, ?, ?, ?)",
            session["user_id"],
            text,
            title,
            base_serving
        )

        return redirect("/")

    return render_template("add.html")

@app.route("/view_recipe/<id>", methods=["GET", "POST"])
def calc_scale(id):
    if "user_id" not in session:
        return redirect(url_for("login"))

    # Fetch recipe and verify ownership
    rows = db.execute(
        "SELECT id, title, ingredients_raw, base_servings FROM recipes WHERE user_id = ? AND id = ?",
        session["user_id"],
        id,
    )
    if len(rows) == 0:
        return "Recipe not found", 404

    recipe = rows[0]
    title = recipe["title"]
    ingredients = recipe["ingredients_raw"]
    base_serve = float(recipe["base_servings"])

    # Determine target servings
    if request.method == "POST":
        raw_target = request.form.get("target")
        try:
            target = float(raw_target)
            if target <= 0:
                target = base_serve
        except (ValueError, TypeError):
            target = base_serve
    else:
        target = base_serve

    scale_factor = target / base_serve

    # Extract ingredients and safely scale numeric items
    data = helpers.extract_scales(ingredients)
    scaled_ing = []
    for item in data:
        num, text = item
        if num is not None:
            new_num = round(float(num) * scale_factor, 2)

            formatted_num = int(new_num) if new_num.is_integer() else new_num
            scaled_ing.append(f"{formatted_num}{text}")
        else:
            scaled_ing.append(text)

    return render_template(
        "view.html",
        scaled_ingredients=scaled_ing,
        title=title,
        base_serve=base_serve,
        target=target,
        scale_factor=round(scale_factor, 2),
        recipe_id=id,
    )

@app.route("/delete/<id>", methods=["POST"])
def delete_recipe(id):
    if "user_id" not in session:
        return redirect(url_for("login"))

    db.execute(
        "DELETE FROM recipes WHERE id = ? AND user_id = ?", id,session["user_id"])
    return redirect(url_for("index"))
