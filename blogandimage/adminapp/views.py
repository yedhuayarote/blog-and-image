from django.shortcuts import render, redirect, get_object_or_404
from blogapp.models import User, Post
from django.contrib.admin.views.decorators import staff_member_required

# Dashboard
@staff_member_required
def dashboard(request):
    users = User.objects.all()
    posts = Post.objects.all()
    return render(request, "dashboard.html", {"users": users, "posts": posts})


# Block/Unblock User
@staff_member_required
def user_block(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.is_blocked = not user.is_blocked
    user.save()
    return redirect("dashboard")


# Delete Post
@staff_member_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    post.delete()
    return redirect("dashboard")
