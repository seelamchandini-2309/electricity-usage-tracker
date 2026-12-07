from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("register/", views.Register.as_view(), name="register"),

    path("appliances/", views.ApplianceList.as_view(), name="appliance_list"),
    path("appliances/add/", views.ApplianceCreate.as_view(), name="appliance_add"),
    path("appliances/<int:pk>/edit/", views.ApplianceUpdate.as_view(), name="appliance_edit"),
    path("appliances/<int:pk>/delete/", views.ApplianceDelete.as_view(), name="appliance_delete"),

    path("logs/", views.LogList.as_view(), name="log_list"),
    path("logs/add/", views.LogCreate.as_view(), name="log_add"),
    path("logs/<int:pk>/edit/", views.LogUpdate.as_view(), name="log_edit"),
    path("logs/<int:pk>/delete/", views.LogDelete.as_view(), name="log_delete"),
]
