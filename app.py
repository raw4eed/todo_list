import os
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
# app.config['SQLALCHMEY_TRACK_MODIFICATIONS'] = False #disable warns
db = SQLAlchemy(app)

class todolist(db.Model):   #create a model 
    __tablename__ = 'todo'
    id = db.Column(db.Integer, primary_key = True) 
    task = db.Column(db.Text, nullable = False)
    date = db.Column(db.DateTime, default = datetime.utcnow) # writes current time
    task_done = db.Column(db.Boolean, default = False)

    def __repr__(self):
        return f"<Id {self.id}>"

@app.route('/')
def index():
    return render_template('index.html')
if __name__ == '__main__':
    app.run()