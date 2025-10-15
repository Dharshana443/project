from django.urls import path
from . import views

urlpatterns = [
    path('', views.listbook, name='booklist'),
    path('createbook', views.createbook, name='createbook'),
    path('details/<int:book_id>/',views.details,name='details'),
    path('update/<int:book_id>/',views.update,name='update'),
    path('delete/<int:book_id>/',views.delete,name='delete'),
    path('index',views.index),# root URL points to createbook
]
