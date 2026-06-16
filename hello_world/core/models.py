from django.db import models


class Asset(models.Model):
    name = models.CharField(max_length=255)
    ticker = models.CharField(max_length=20)
    supply = models.BigIntegerField()
    price = models.DecimalField(max_digits=20, decimal_places=6)
    data = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return f"{self.name} ({self.ticker})"
