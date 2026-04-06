from blog.views import *
from django.urls import path
urlpatterns = [
    path('', index, name="index"),
    path('electronic/', electronic , name="electronic"),
    path('fashion/', fashion , name="fashion"),
    path('jewellery/', jewellery , name="jewellery"),
    path('detel/<int:id>/', index_detel, name="detel"),
    path('search', search, name="search"),

    path('home_create/', HomeCreateView.as_view(), name="home_create"),
    path('home_update/<int:id>/', HomeUpdateView.as_view(), name="home_update"),
    path('home_delete/<int:id>/', HomeDeleteView.as_view(), name="home_delete"),
    ]