from django import forms
from django.utils import timezone
from .models import Appliance, UsageLog


class ApplianceForm(forms.ModelForm):
    class Meta:
        model = Appliance
        fields = ["name", "wattage"]


class UsageLogForm(forms.ModelForm):
    class Meta:
        model = UsageLog
        fields = ["appliance", "date", "hours"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        # A user can only pick their own appliances
        self.fields["appliance"].queryset = Appliance.objects.filter(user=user)
        self.fields["date"].initial = timezone.localdate()
