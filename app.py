import json
import os
from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

client = MongoClient(os.getenv("MONGO_URI"), serverSelectionTimeoutMS=5000)
collection = client["assignment_db"]["submissions"]


# Task 1: read data from a file and return it as JSON
@app.route("/api")
def api():
    with open("data.json", "r") as f:
        data = json.load(f)
    return jsonify(data)


# Task 2: form page
@app.route("/", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        try:
            if not name or not email:
                raise ValueError("Name and email are required.")
            collection.insert_one({"name": name, "email": email})
            return redirect(url_for("success"))
        except Exception as e:
            return render_template("form.html", error=str(e))
    return render_template("form.html", error=None)


@app.route("/success")
def success():
    return render_template("success.html")


# To-Do page (frontend)
@app.route("/todo")
def todo():
    return render_template("todo.html")


if __name__ == "__main__":
    app.run(debug=True)
