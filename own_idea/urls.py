# from urls import urlpatterns
from django.urls import path
from .views import main_view
from . import views
urlpatterns = [
    # path ('main_view/',main_view,name ='main_view'),this normal url
    # own_idea/urls.py




    # --- School URLs ---
    path('api/schools/', views.school_list_create, name='school_list_create'),          # GET (list) / POST (create)
    path('api/schools/<int:pk>/', views.school_detail, name='school_detail'),           # GET / PUT / DELETE by ID

    # --- Course URLs ---
    path('api/courses/', views.course_list_create, name='course_list_create'),          # GET (list) / POST (create)
    path('api/courses/<int:pk>/', views.course_detail, name='course_detail'),           # GET / PUT / DELETE by ID


]

