from collections import defaultdict

from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import ApplianceForm, UsageLogForm
from .models import Appliance, UsageLog, calculate_bill


class Register(CreateView):
    form_class = UserCreationForm
    template_name = "registration/login.html"   # reuses the login page layout
    success_url = reverse_lazy("login")
    extra_context = {"title": "Register", "button": "Create account"}


# ---------- Appliance CRUD (each user sees only their own rows) ----------
class ApplianceMixin(LoginRequiredMixin):
    model = Appliance
    success_url = reverse_lazy("appliance_list")

    def get_queryset(self):
        return Appliance.objects.filter(user=self.request.user)


class ApplianceList(ApplianceMixin, ListView):
    pass                                           # template: tracker/appliance_list.html


class ApplianceCreate(ApplianceMixin, CreateView):
    form_class = ApplianceForm
    template_name = "tracker/form.html"
    extra_context = {"title": "Add appliance"}

    def form_valid(self, form):
        form.instance.user = self.request.user     # attach the logged-in user
        return super().form_valid(form)


class ApplianceUpdate(ApplianceMixin, UpdateView):
    form_class = ApplianceForm
    template_name = "tracker/form.html"
    extra_context = {"title": "Edit appliance"}


class ApplianceDelete(ApplianceMixin, DeleteView):
    template_name = "tracker/confirm_delete.html"


# ---------- Usage log CRUD ----------
class LogMixin(LoginRequiredMixin):
    model = UsageLog
    success_url = reverse_lazy("log_list")

    def get_queryset(self):
        return UsageLog.objects.filter(appliance__user=self.request.user)


class LogFormMixin(LogMixin):
    form_class = UsageLogForm
    template_name = "tracker/form.html"

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs


class LogList(LogMixin, ListView):
    pass                                           # template: tracker/usagelog_list.html


class LogCreate(LogFormMixin, CreateView):
    extra_context = {"title": "Add usage log"}


class LogUpdate(LogFormMixin, UpdateView):
    extra_context = {"title": "Edit usage log"}


class LogDelete(LogMixin, DeleteView):
    template_name = "tracker/confirm_delete.html"


# ---------- Dashboard ----------
@login_required
def dashboard(request):
    logs = UsageLog.objects.filter(appliance__user=request.user).select_related("appliance")
    monthly = defaultdict(float)                   # {"2026-12": units, ...}
    for log in logs:
        monthly[log.date.strftime("%Y-%m")] += log.units

    this_month = monthly.get(timezone.localdate().strftime("%Y-%m"), 0)
    months = sorted(monthly)[-6:]                  # last 6 months for the chart
    return render(request, "tracker/dashboard.html", {
        "units": round(this_month, 1),
        "bill": calculate_bill(this_month),
        "appliance_count": Appliance.objects.filter(user=request.user).count(),
        "labels": months,
        "values": [round(monthly[m], 1) for m in months],
    })
