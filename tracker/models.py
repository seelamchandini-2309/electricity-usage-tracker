from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

# Bill slabs: (units in this slab, rupees per unit). None = all remaining units.
# These are sample rates - change them to match your electricity board.
SLABS = [(100, 3), (100, 5), (100, 7), (None, 9)]


def calculate_bill(units):
    """Slab-wise bill: each block of units is charged at its own rate."""
    bill, left = 0, units
    for size, rate in SLABS:
        used = left if size is None else min(left, size)
        bill += used * rate
        left -= used
    return round(bill, 2)


class Appliance(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    wattage = models.PositiveIntegerField(help_text="Power rating in watts, e.g. 1500")

    def __str__(self):
        return f"{self.name} ({self.wattage} W)"


class UsageLog(models.Model):
    appliance = models.ForeignKey(Appliance, on_delete=models.CASCADE)
    date = models.DateField()
    hours = models.DecimalField(
        max_digits=4, decimal_places=1,
        validators=[MinValueValidator(0), MaxValueValidator(24)],
        help_text="Hours used that day (0-24)",
    )

    class Meta:
        ordering = ["-date"]

    @property
    def units(self):
        """Energy in kWh (units) = watts x hours / 1000."""
        return float(self.appliance.wattage) * float(self.hours) / 1000
