from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField
from wtforms.validators import DataRequired, NumberRange

class StudentForm(FlaskForm):
    name = StringField('Student Name', validators=[DataRequired()])
    roll_no = StringField('Roll Number', validators=[DataRequired()])
    math = IntegerField('Math Marks (0-100)', validators=[DataRequired(), NumberRange(min=0, max=100)])
    science = IntegerField('Science Marks (0-100)', validators=[DataRequired(), NumberRange(min=0, max=100)])
    english = IntegerField('English Marks (0-100)', validators=[DataRequired(), NumberRange(min=0, max=100)])
    submit = SubmitField('Add Student & Calculate Result')