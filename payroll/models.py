from django.db import models
from employees.models import Employee

class SalaryAdvance(models.Model):

    STATUS_CHOICES = [
        ('OPEN', 'Open'),
        ('COMPLETED', 'Completed'),
    ]

    name = models.CharField(max_length=100)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    advanced_amount = models.DecimalField(max_digits=10, decimal_places=2)
    repaid_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    remaining_amount = models.DecimalField(max_digits=10, decimal_places=2)
    disbursement_date = models.DateField()
    reason = models.TextField()
    emi_deduction_start_month = models.CharField(max_length=30)
    installment_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='OPEN'
    )

    def __str__(self):
        return self.name