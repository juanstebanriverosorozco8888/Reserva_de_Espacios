from django.shortcuts import (
    render,
    redirect
)

from django.contrib import messages

from config.firebase import db

from resources.services import (
    get_resources,
    get_resource
)

from .services import *


def reservation_list_view(
    request
):

    reservations = get_reservations()

    return render(
        request,
        'reservations/list.html',
        {
            'reservations': reservations
        }
    )

def my_reservations_view(
    request
):

    uid = request.jwt_user[
        'uid'
    ]

    reservations = get_user_reservations(
        uid
    )

    return render(
        request,
        'reservations/my_reservations.html',
        {
            'reservations': reservations
        }
    )

def create_reservation_view(request):

    resources = get_resources()

    all_users = get_users()

    current_uid = request.jwt_user['uid']

    users = []

    for user in all_users:

        if user['id'] != current_uid:

            users.append(user)

    if request.method == 'POST':

        title = request.POST.get(
            'title'
        )

        resource_id = request.POST.get(
            'resource_id'
        )

        assigned_to = request.POST.get(
            'assigned_to'
        )


        reservation_date = request.POST.get(
            'reservation_date'
        )

        start_time = request.POST.get(
            'start_time'
        )

        end_time = request.POST.get(
            'end_time'
        )

        resource = get_resource(
            resource_id
        )
    
        selected_user = None

        for user in users:

            if user['id'] == assigned_to:

                selected_user = user

                break

        if not selected_user:

            messages.error(
                request,
                'Usuario no encontrado.'
            )

            return redirect(
                'create_reservation'
            )

        name = selected_user['name']
        

        if not resource:

            messages.error(
                request,
                'El recurso seleccionado no existe.'
            )

            return redirect(
                'create_reservation'
            )

        success = create_reservation(

            title,

            resource_id,

            resource['title'],

            assigned_to,

            name,

            reservation_date,

            start_time,

            end_time
        )

        if not success:

            messages.error(

                request,

                'Ya existe una reserva para ese recurso en ese horario.'
            )

            return redirect(
                'create_reservation'
            )

        messages.success(

            request,

            'Reserva creada correctamente.'
        )

        return redirect(
            'reservation_list'
        )

    return render(

        request,

        'reservations/create.html',

        {

            'resources': resources,

            'users': users
        }
    )

def create_reservation_user_view(request):

    resources = get_resources()

    all_users = get_users()

    current_uid = request.jwt_user['uid']

    users = []

    for user in all_users:

        if user['id'] == current_uid:

            users.append(user)

    if request.method == 'POST':

        title = request.POST.get(
            'title'
        )

        resource_id = request.POST.get(
            'resource_id'
        )

        assigned_to = request.POST.get(
            'assigned_to'
        )


        reservation_date = request.POST.get(
            'reservation_date'
        )

        start_time = request.POST.get(
            'start_time'
        )

        end_time = request.POST.get(
            'end_time'
        )

        resource = get_resource(
            resource_id
        )
    
        selected_user = None

        for user in users:

            if user['id'] == assigned_to:

                selected_user = user

                break

        if not selected_user:

            messages.error(
                request,
                'Usuario no encontrado.'
            )

            return redirect(
                'create_reservation'
            )

        name = selected_user['name']
        

        if not resource:

            messages.error(
                request,
                'El recurso seleccionado no existe.'
            )

            return redirect(
                'create_reservation_user'
            )

        success = create_reservation(

            title,

            resource_id,

            resource['title'],

            assigned_to,

            name,

            reservation_date,

            start_time,

            end_time
        )

        if not success:

            messages.error(

                request,

                'Ya existe una reserva para ese recurso en ese horario.'
            )

            return redirect(
                'create_reservation'
            )

        messages.success(

            request,

            'Reserva creada correctamente.'
        )

        return redirect(
            'my_reservations'
        )

    return render(

        request,

        'reservations/create_user.html',

        {

            'resources': resources,

            'users': users
        }
    )

def cancel_reservation_view(

    request,

    reservation_id
):

    cancel_reservation(
        reservation_id
    )

    messages.success(
        request,
        'Reserva cancelada exitosamente.'
    )

    return redirect(
        'reservation_list'
    )

def cancel_reservation_view_user(

    request,

    reservation_id
):

    cancel_reservation(
        reservation_id
    )

    messages.success(
        request,
        'Reserva cancelada exitosamente.'
    )

    return redirect(
        'my_reservations'
    )


def edit_reservation_view(
    request,
    reservation_id
):

    reservation = get_reservation(
        reservation_id
    )

    resources = get_resources()

    users = get_users()

    if request.method == 'POST':

        update_reservation(

            reservation_id,

            {

                'title': request.POST.get(
                    'title'
                ),

                'reservation_date': request.POST.get(
                    'reservation_date'
                ),

                'start_time': request.POST.get(
                    'start_time'
                ),

                'end_time': request.POST.get(
                    'end_time'
                )

            }
        )

        messages.success(

            request,

            'Reserva actualizada correctamente.'
        )

        return redirect(
            'reservation_list'
        )

    return render(

        request,

        'reservations/edit.html',

        {

            'reservation': reservation,

            'resources': resources,

            'users': users
        }
    )
