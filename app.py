import os
from flask import Flask, render_template, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
# app.config['SQLALCHMEY_TRACK_MODIFICATIONS'] = False #disable warns
db = SQLAlchemy(app)

class todolist(db.Model):   #create a model 
    __tablename__ = 'todo'
    id = db.Column(db.Integer, primary_key = True) 
    cont = db.Column(db.Text, nullable = False)
    date = db.Column(db.DateTime, default = datetime.utcnow) # writes current time
    task_done = db.Column(db.Boolean, default = False)

    def __repr__(self):
        return f"<Id {self.id}>"

@app.route('/done/<int:id>')
def done(id):
    pass

@app.route('/delete/<int:id>')
def delete(id):
    pass

@app.route('/edit/<int:id>')
def edit(id):
    pass

@app.route('/')
def index():
    tasks = todolist.query.order_by(todolist.date).all()
    return render_template('index.html', tasks=tasks)
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run()