from config.firebase import db
from firebase_admin import firestore


def create_resource(
    title,
    description,
    capacity,
    resource_type,
    status,
    created_by
):

    doc_ref = db.collection(
        'resources'
    ).document()

    doc_ref.set({

        'title': title,

        'description': description,

        'capacity': int(capacity),

        'type': resource_type,

        'status': status,

        'created_by': created_by
    })

    return doc_ref.id

def get_resources():

    resources = []

    docs = db.collection(
        'resources'
    ).stream()

    for doc in docs:

        resource = doc.to_dict()

        resource['id'] = doc.id

        resources.append(resource)

    return resources

def get_resource(resource_id):

    doc = db.collection(
        'resources'
    ).document(
        resource_id
    ).get()

    if doc.exists:

        resource = doc.to_dict()

        resource['id'] = doc.id

        return resource

    return None

def get_resource_by_name(resource_name):

    doc = db.collection(
        'resources'
    ).document(
        resource_name
    ).get()

    if doc.exists:

        resource = doc.to_dict()

        resource['id'] = doc.id

        return resource

    return None

def update_resource(
    resource_id,
    data
):

    db.collection(
        'resources'
    ).document(
        resource_id
    ).update(data)

def delete_resource(
    resource_id
):

    db.collection(
        'resources'
    ).document(
        resource_id
    ).delete()

