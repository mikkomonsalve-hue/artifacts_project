from django.urls import path
from .views import (
    home, signup_view,
    artifact_list, artifact_detail, artifact_create, artifact_update, artifact_delete,
    activity_logs, CustomLoginView, CustomLogoutView
)

urlpatterns = [
    # Home + Auth
    path("", home, name="home"),
    path("signup/", signup_view, name="signup"),
    path("login/", CustomLoginView.as_view(), name="login"),
    path("logout/", CustomLogoutView.as_view(), name="logout"),

    # Artifact CRUD
    path("artifacts/", artifact_list, name="artifact_list"),
    path("artifacts/create/", artifact_create, name="artifact_create"),
    path("artifacts/<uuid:pk>/", artifact_detail, name="artifact_detail"),
    path("artifacts/<uuid:pk>/update/", artifact_update, name="artifact_update"),
    path("artifacts/<uuid:pk>/delete/", artifact_delete, name="artifact_delete"),

    # Activity Logs
    path("logs/", activity_logs, name="activity_logs"),
]
