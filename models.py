from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    roll_no = db.Column(db.String(50), unique=True, nullable=False)
    math = db.Column(db.Integer, default=0)
    science = db.Column(db.Integer, default=0)
    english = db.Column(db.Integer, default=0)
    total = db.Column(db.Integer, default=0)
    percentage = db.Column(db.Float, default=0.0)
    grade = db.Column(db.String(10), default='F')
    date_added = db.Column(db.DateTime, default=datetime.utcnow)

    def calculate_grade(self):
        if self.total >= 360:
            self.grade = 'A'
        elif self.total >= 300:
            self.grade = 'B'
        elif self.total >= 240:
            self.grade = 'C'
        elif self.total >= 180:
            self.grade = 'D'
        else:
            self.grade = 'F'