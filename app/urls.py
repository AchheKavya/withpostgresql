from django.urls import path
from . import views

urlpatterns=[
    path('insert/',views.insert_test_data),
    path('view/',views.view_test_data),
    path('template/',views.template),
]
