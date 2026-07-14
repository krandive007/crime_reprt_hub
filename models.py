from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(100), unique=True, nullable=False)

    phone = db.Column(db.String(15), nullable=False)

    address = db.Column(db.Text)

    password = db.Column(db.String(255), nullable=False)

    role = db.Column(db.String(20), default="user")


class Police(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    badge_no = db.Column(db.String(50), unique=True)

    station = db.Column(db.String(100))

    phone = db.Column(db.String(15))

    email = db.Column(db.String(100))

    password = db.Column(db.String(255))


class Complaint(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer)

    crime_type = db.Column(db.String(100))

    location = db.Column(db.String(150))

    description = db.Column(db.Text)

    status = db.Column(db.String(50), default="Pending")

    assigned_police = db.Column(db.Integer)

    remarks = db.Column(db.Text)

    date = db.Column(db.String(30))
    