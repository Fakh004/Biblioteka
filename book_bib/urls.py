from django.urls import path
from .views import *


urlpatterns = [
  path('', book_list, name='book_list'),
  path('book_details_veiw/<int:pk>/', book_detail_veiw, name='book_detail_veiw'),
  path('book_delete/<int:pk>/', property_delete_view, name='book_delete'),
  path('book_add/', book_add, name='book_add'),
  path('book_edit/<int:pk>/', book_edit, name='book_edit'),
  path('register/', register_view, name='register'),
  path('login/', login_view, name='login'),
  path('logout/', logout_view, name='logout'),
] 
