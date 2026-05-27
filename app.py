from ai import generate_essay
from database import conn_db, create_tables

from flask import Flask, render_template, redirect, request, session
from docx import Document

app = Flask(__name__)

app.secret_key = "kadmasmdk"

create_tables()

@app.route("/")
def home():
    pass

@app.route("/generate")
def generate():
    pass

@app.route("/register")
def register():
    pass

@app.route("/logout")
def logout():
    pass

@app.route("/history")
def history():
    pass