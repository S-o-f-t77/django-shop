from contacts import views
from django.urls import path

app_name = 'contacts'

urlpatterns = [
    path('contacts/', views.ContactFormView.as_view(), name='contact'),
]