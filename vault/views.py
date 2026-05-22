from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.views import LoginView, LogoutView
from django.core.paginator import Paginator
from datetime import datetime

from .models import Artifact, ActivityLog


# --- Home view ---
def home(request):
    context = {}
    if request.user.is_authenticated:
        artifacts = Artifact.objects.filter(user=request.user)
        logs = ActivityLog.objects.filter(user=request.user)
        context = {
            "artifact_count": artifacts.count(),
            "log_count": logs.count(),
            "latest_artifact": artifacts.order_by("-discovered_at").first(),
        }
    return render(request, "vault/home.html", context)


# --- Signup view ---
def signup_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            ActivityLog.objects.create(user=user, action="Signed up")
            messages.success(request, "Account created successfully!")
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "vault/signup.html", {"form": form})


# --- Authentication logging ---
class CustomLoginView(LoginView):
    template_name = "vault/login.html"

    def form_valid(self, form):
        response = super().form_valid(form)
        ActivityLog.objects.create(user=self.request.user, action="Logged in")
        return response


class CustomLogoutView(LogoutView):
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            ActivityLog.objects.create(user=request.user, action="Logged out")
        return super().dispatch(request, *args, **kwargs)


# --- Artifact CRUD logging ---
@login_required
def artifact_list(request):
    artifacts = Artifact.objects.filter(user=request.user)
    paginator = Paginator(artifacts, 10)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    context = {
        "page_obj": page_obj,
        "artifact_count": artifacts.count(),
        "log_count": ActivityLog.objects.filter(user=request.user).count(),
        "latest_artifact": artifacts.order_by("-discovered_at").first(),
    }
    return render(request, "vault/artifact_list.html", context)


@login_required
def artifact_detail(request, pk):
    artifact = get_object_or_404(Artifact, pk=pk, user=request.user)
    return render(request, "vault/artifact_detail.html", {"artifact": artifact})

@login_required
def artifact_create(request):
    if request.method == "POST":
        name = request.POST.get("name")

        # ✅ Check if artifact with same name already exists for this user
        if Artifact.objects.filter(user=request.user, name__iexact=name).exists():
            messages.error(request, f"Artifact '{name}' already exists.")
            return redirect("artifact_list")

        try:
            discovered_at = datetime.strptime(request.POST.get("discovered_at"), "%Y-%m-%d").date()
        except (ValueError, TypeError):
            discovered_at = datetime.now().date()

        artifact = Artifact.objects.create(
            user=request.user,
            name=name,
            description=request.POST.get("description"),
            origin=request.POST.get("origin"),
            discovered_at=discovered_at,
        )

        # ✅ Log creation
        ActivityLog.objects.create(user=request.user, action="Created artifact", artifact=artifact)

        messages.success(request, "Artifact created successfully!")
        return redirect("artifact_list")

    return render(request, "vault/create_artifact.html")

@login_required
def artifact_update(request, pk):
    artifact = get_object_or_404(Artifact, pk=pk, user=request.user)
    if request.method == "POST":
        artifact.name = request.POST.get("name")
        artifact.description = request.POST.get("description")
        artifact.origin = request.POST.get("origin")
        try:
            artifact.discovered_at = datetime.strptime(request.POST.get("discovered_at"), "%Y-%m-%d").date()
        except (ValueError, TypeError):
            artifact.discovered_at = datetime.now().date()
        artifact.save()
        ActivityLog.objects.create(user=request.user, action="Updated artifact", artifact=artifact)
        messages.success(request, "Artifact updated successfully!")
        return redirect("artifact_detail", pk=pk)
    return render(request, "vault/update_artifact.html", {"artifact": artifact})


@login_required
def artifact_delete(request, pk):
    artifact = get_object_or_404(Artifact, pk=pk, user=request.user)
    if request.method == "POST":
        ActivityLog.objects.create(user=request.user, action="Deleted artifact", artifact=artifact)
        artifact.delete()
        messages.success(request, "Artifact deleted successfully!")
        return redirect("artifact_list")
    return render(request, "vault/delete_artifact.html", {"artifact": artifact})


# --- Activity Logs ---
@login_required
def activity_logs(request):
    logs = ActivityLog.objects.filter(user=request.user).order_by("-timestamp")
    artifacts = Artifact.objects.filter(user=request.user)
    context = {
        "logs": logs,
        "artifact_count": artifacts.count(),
        "log_count": logs.count(),
        "latest_action": logs.first(),
    }
    return render(request, "vault/activity_logs.html", context)
