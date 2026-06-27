from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# Event Model
class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    date = db.Column(db.String(50), nullable=False)
    location = db.Column(db.String(100), nullable=False)


# Registration Model
class Registration(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    event_id = db.Column(db.Integer, db.ForeignKey('event.id'), nullable=False)


# Create Database
with app.app_context():
    db.create_all()


@app.route('/')
def home():
    return "Event Registration System API is Running!"


# Add Event API
@app.route('/add_event', methods=['POST'])
def add_event():
    data = request.get_json()

    event = Event(
        name=data['name'],
        date=data['date'],
        location=data['location']
    )

    db.session.add(event)
    db.session.commit()

    return jsonify({"message": "Event Added Successfully"})


# View All Events
@app.route('/events', methods=['GET'])
def get_events():

    events = Event.query.all()

    output = []

    for event in events:
        output.append({
            "id": event.id,
            "name": event.name,
            "date": event.date,
            "location": event.location
        })

    return jsonify(output)

# View Single Event
@app.route('/events/<int:event_id>', methods=['GET'])
def get_event(event_id):

    event = Event.query.get(event_id)

    if event:
        return jsonify({
            "id": event.id,
            "name": event.name,
            "date": event.date,
            "location": event.location
        })

    return jsonify({
        "message": "Event Not Found"
    }), 404


# Register User
@app.route('/register', methods=['POST'])
def register():

    data = request.get_json()

    registration = Registration(
        user_name=data['user_name'],
        email=data['email'],
        event_id=data['event_id']
    )

    db.session.add(registration)
    db.session.commit()

    return jsonify({"message": "Registration Successful"})


# View Registrations
@app.route('/registrations', methods=['GET'])
def registrations():

    data = Registration.query.all()

    output = []

    for r in data:
        output.append({
            "id": r.id,
            "user_name": r.user_name,
            "email": r.email,
            "event_id": r.event_id
        })

    return jsonify(output)

# Cancel Registration
@app.route('/registration/<int:id>', methods=['DELETE'])
def cancel_registration(id):

    registration = Registration.query.get(id)

    if registration:
        db.session.delete(registration)
        db.session.commit()

        return jsonify({
            "message": "Registration Cancelled Successfully"
        })

    return jsonify({
        "message": "Registration Not Found"
    }), 404


if __name__ == '__main__':
    app.run(debug=True)