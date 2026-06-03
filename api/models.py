from django.db import models


class Transaction(models.Model):
    CURRENCY_CHOICES = [
        ('USD', 'USD'),
        ('EUR', 'EUR'),
        ('KGS', 'KGS'),
        ('RUB', 'RUB'),
    ]

    transaction_id = models.CharField(max_length=255, unique=True)
    user_id = models.PositiveIntegerField()
    amount = models.DecimalField(max_digits=14, decimal_places=2)
    currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default='USD')
    timestamp = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.transaction_id} — {self.amount} {self.currency}'
