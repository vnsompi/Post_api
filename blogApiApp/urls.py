from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('get-all-posts/', views.GetAllPosts, name='get_all_posts'),
    path('create-post/', views.CreatePost, name='create_post'),
    path('delete-post/<int:post_id>/', views.DeletePost, name='delete_post'),
    path('get-post/<int:post_id>/', views.GetPost, name='get_post'),
    path('update-post/<int:post_id>/', views.update_post, name='update_post'),

]