from config.firebase import db
from firebase_admin import firestore


def create_reservation(
    title,
    resource_id,
    resource_title,
    assigned_to,
    name,
    reservation_date,
    start_time,
    end_time
):

    existing = db.collection(
        'reservations'
    ).where(
        'resource_id',
        '==',
        resource_id
    ).where(
        'reservation_date',
        '==',
        reservation_date
    ).stream()

    for doc in existing:

        reservation = doc.to_dict()

        if (
            start_time < reservation['end_time']
            and
            end_time > reservation['start_time']
            and
            reservation['status'] == 'Activa'
        ):

            return False

    db.collection(
        'reservations'
    ).add({

        'title': title,

        'resource_id': resource_id,

        'resource_title': resource_title,

        'assigned_to': assigned_to,

        'user_name': name,

        'reservation_date': reservation_date,

        'start_time': start_time,

        'end_time': end_time,

        'status': 'Activa',

        'created_at': firestore.SERVER_TIMESTAMP
    })

    return True

def get_reservations():

    reservations = []

    docs = db.collection(
        'reservations'
    ).stream()

    for doc in docs:

        reservation = doc.to_dict()

        reservation['id'] = doc.id

        reservations.append(
            reservation
        )

    return reservations

def get_user_reservations(uid):

    reservations = []

    docs = db.collection(
        'reservations'
    ).where(
        'assigned_to',
        '==',
        uid
    ).stream()

    for doc in docs:

        reservation = doc.to_dict()

        reservation['id'] = doc.id

        reservations.append(
            reservation
        )

    return reservations

def get_reservation(
    reservation_id
):
    doc = db.collection(
        'reservations'
    ).document(
        reservation_id
    ).get()

    if doc.exists:
        reservation = doc.to_dict()
        reservation['id'] = doc.id
        return reservation

    return None

def update_reservation(
    reservation_id,
    data
):

    db.collection(
        'reservations'
    ).document(
        reservation_id
    ).update(data)

def cancel_reservation(
    reservation_id
):

    db.collection(
        'reservations'
    ).document(
        reservation_id
    ).update({

        'status': 'Cancelada'
    })


def get_users():

    users = []

    docs = db.collection(
        'users'
    ).stream()

    for doc in docs:

        user = doc.to_dict()

        user['id'] = doc.id

        users.append(user)

    return users

def edit_reservation(
    reservation_id,
    data
):

    db.collection(
        'reservations'
    ).document(
        reservation_id
    ).update(
        data
    )
