from django.shortcuts import (
    render,
    redirect
)

from django.contrib import messages

from config.firebase import db

from .services import (
    create_resource,
    get_resources,
    get_resource,
    update_resource,
    delete_resource
)


def resource_list_view(request):

    resources = get_resources()

    return render(
        request,
        'resources/list.html',
        {
            'resources': resources
        }
    )


def create_resource_view(request):

    if request.method == 'POST':

        create_resource(

            request.POST.get('title'),

            request.POST.get('description'),

            request.POST.get('capacity'),

            request.POST.get('type'),

            request.POST.get('status'),

            request.jwt_user['uid']
        )

        return redirect(
            'resource_list'
        )

    return render(
        request,
        'resources/create.html'
    )


def edit_resource_view(
    request,
    resource_id
):

    resource = get_resource(
        resource_id
    )

    if request.method == 'POST':

        update_resource(

            resource_id,

            {

                'title': request.POST.get('title'),

                'description': request.POST.get('description'),

                'capacity': int(
                    request.POST.get('capacity')
                ),

                'type': request.POST.get('type'),

                'status': request.POST.get('status')
            }
        )

        return redirect(
            'resource_list'
        )

    return render(

        request,

        'resources/edit.html',

        {

            'resource': resource
        }
    )

def delete_resource_view(
    request,
    resource_id
):

    delete_resource(
        resource_id
    )

    return redirect(
        'resource_list'
    )