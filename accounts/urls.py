from django.urls import path
from .views import add_tag_view, register_university_view, register_lab_view, user_register_view, login_view, logout_view, user_page_view, add_career_view, university_detail_view, lab_detail_view

app_name = 'accounts'

urlpatterns = [
    path('add_tag/', add_tag_view, name='add_tag'),
    path('register_university/', register_university_view, name='register_university'),
    path('register_lab/', register_lab_view , name='register_lab'),
    path('user_register/', user_register_view, name='user_register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('user_page/', user_page_view, name='user_page'),
    path('add_career/', add_career_view, name='add_career'),
    path('university_detail/<uuid:pk>/', university_detail_view, name='university_detail'),
    path('lab_detail/<uuid:pk>/', lab_detail_view, name='lab_detail'),
]