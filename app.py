from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


class todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    description = db.Column(db.Boolean)

    def __repr__(self):
        return f'<Todo {self.title}>'

@app.home.route('/')
def home():
    return "Hello, World!"


@app.post("/add")
def add_todo():
    title = request.form['title']
    description = request.form['description']
    new_todo = todo(title=title, description=description)
    db.session.add(new_todo)
    db.session.commit()
    return redirect(url_for('home'))

@app.get("/update/<int:todo_id>")
def update(todo_id):
    todo=db.session.query(todo).filter_by(id=todo_id).first()
    todo.complete = not todo.complete
    db.session.commit() 
    return redirect(url_for('home'))

@app.get("/delete/<int:todo_id>")
def delete(todo_id):
    todo=db.session.query(todo).filter_by(id=todo_id).first()
    db.session.delete(todo)
    db.session.commit()
    return redirect(url_for('home'))
