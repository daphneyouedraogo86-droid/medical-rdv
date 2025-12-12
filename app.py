from flask import Flask, render_template, redirect, url_for, request, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///data.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(50))
    notes = db.Column(db.Text)

class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'), nullable=False)
    patient = db.relationship('Patient', backref=db.backref('appointments', lazy=True))
    start_time = db.Column(db.DateTime, nullable=False)
    duration_minutes = db.Column(db.Integer, default=30)
    reason = db.Column(db.String(250))

@app.before_first_request
def create_tables():
    db.create_all()

@app.route('/')
def index():
    appointments = Appointment.query.order_by(Appointment.start_time).all()
    return render_template('index.html', appointments=appointments, now=datetime.now())

@app.route('/patients')
def patients():
    patients = Patient.query.order_by(Patient.name).all()
    return render_template('patients.html', patients=patients)

@app.route('/patients/new', methods=['GET','POST'])
def new_patient():
    if request.method == 'POST':
        name = request.form.get('name')
        phone = request.form.get('phone')
        notes = request.form.get('notes')
        if not name:
            flash('Le nom est requis.')
            return redirect(url_for('new_patient'))
        p = Patient(name=name, phone=phone, notes=notes)
        db.session.add(p); db.session.commit()
        flash('Patient créé.')
        return redirect(url_for('patients'))
    return render_template('new_patient.html')

@app.route('/appointments/new', methods=['GET','POST'])
def new_appointment():
    patients = Patient.query.order_by(Patient.name).all()
    if request.method == 'POST':
        patient_id = request.form.get('patient_id')
        date = request.form.get('date')
        time = request.form.get('time')
        reason = request.form.get('reason')
        duration = request.form.get('duration') or 30
        if not (patient_id and date and time):
            flash('Patient, date et heure requis.')
            return redirect(url_for('new_appointment'))
        dt = datetime.fromisoformat(date + 'T' + time)
        ap = Appointment(patient_id=int(patient_id), start_time=dt, duration_minutes=int(duration), reason=reason)
        db.session.add(ap); db.session.commit()
        flash('Rendez-vous créé.')
        return redirect(url_for('index'))
    return render_template('new_appointment.html', patients=patients)

@app.route('/appointments/<int:id>/delete', methods=['POST'])
def delete_appointment(id):
    ap = Appointment.query.get_or_404(id)
    db.session.delete(ap); db.session.commit()
    flash('Rendez-vous supprimé.')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
