from django.urls import path

from .views import *

urlpatterns = [

    path(
        '',
        resource_list_view,
        name='resource_list'
    ),

    path(
        'create/',
        create_resource_view,
        name='create_resource'
    ),

    path(
        'edit/<str:resource_id>/',
        edit_resource_view,
        name='edit_resource'
    ),

    path(
        'delete/<str:resource_id>/',
        delete_resource_view,
        name='delete_resource'
    )
]