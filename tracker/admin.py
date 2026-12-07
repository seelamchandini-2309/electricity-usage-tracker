from django.contrib import admin
from .models import Appliance, UsageLog

admin.site.register(Appliance)
admin.site.register(UsageLog)
