from django.db import models
from django.core.validators import MinValueValidator

class Transaction(models.Model):
    SIDE_CHOICES = [("BUY", "Buy"), ("SELL", "Sell")]
    symbol = models.CharField(max_length=20)
    side = models.CharField(max_length=4, choices=SIDE_CHOICES)
    quantity = models.DecimalField(max_digits=14, decimal_places=4, validators=[MinValueValidator(0.0001)])
    price = models.DecimalField(max_digits=14, decimal_places=2, validators=[MinValueValidator(0.01)])
    traded_on = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-traded_on", "-created_at"]

    def __str__(self):
        return f"{self.side} {self.quantity} {self.symbol}"
