from django.urls import path

from .views import (
    edit_reservation_view,
    reservation_list_view,
    create_reservation_view,
    create_reservation_user_view,
    my_reservations_view,
    cancel_reservation_view,
    cancel_reservation_view_user,
)

urlpatterns = [
    path("", reservation_list_view, name="reservation_list"),
    path("create/", create_reservation_view, name="create_reservation"),
    path("create_user/", create_reservation_user_view, name="create_reservation_user"),
    path("my/", my_reservations_view, name="my_reservations"),
    path(
        "cancel/<str:reservation_id>/",
        cancel_reservation_view,
        name="cancel_reservation",
    ),
    path(
        "cancel_user/<str:reservation_id>/",
        cancel_reservation_view_user,
        name="cancel_reservation_user",
    ),
    path(
        "edit/<str:reservation_id>/",
        edit_reservation_view,
        name="edit_reservation",
    ),
]
