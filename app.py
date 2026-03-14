from flask import Flask, render_template, redirect, url_for, flash
from config import Config
from models import db, Student
from forms import StudentForm

app = Flask(__name__)
app.config.from_object(Config)

# Initialize Database
db.init_app(app)

# Create tables
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    students = Student.query.all()
    return render_template('index.html', students=students)

@app.route('/add', methods=['GET', 'POST'])
def add_student():
    form = StudentForm()
    if form.validate_on_submit():
        # Calculate totals
        total = form.math.data + form.science.data + form.english.data
        percentage = (total / 300) * 100
        
        # Determine Grade
        grade = 'F'
        if total >= 360: grade = 'A'
        elif total >= 300: grade = 'B'
        elif total >= 240: grade = 'C'
        elif total >= 180: grade = 'D'

        new_student = Student(
            name=form.name.data,
            roll_no=form.roll_no.data,
            math=form.math.data,
            science=form.science.data,
            english=form.english.data,
            total=total,
            percentage=round(percentage, 2),
            grade=grade
        )
        
        db.session.add(new_student)
        db.session.commit()
        flash('Student added successfully!', 'success')
        return redirect(url_for('index'))
    
    return render_template('add_student.html', form=form)

@app.route('/result/<int:id>')
def result(id):
    student = Student.query.get_or_404(id)
    return render_template('result.html', student=student)

@app.route('/delete/<int:id>')
def delete(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    flash('Student deleted successfully!', 'danger')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)