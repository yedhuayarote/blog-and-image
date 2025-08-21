from django.urls import path
from . import views


urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("user/<int:user_id>/block/", views.user_block, name="user_block"),
    path("post/<int:post_id>/delete/", views.delete_post, name="delete_post"),
]
