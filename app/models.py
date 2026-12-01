from django.db import models
from django.contrib.auth.models import User


class Pro(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    phone = models.IntegerField(null=True)
    pro_pic = models.ImageField(upload_to='profile', blank=True)
    income = models.PositiveIntegerField(default=0, verbose_name="Income total")

    def __str__(self):
        return self.user.username


class Expenses(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255, blank=True)
    amount = models.IntegerField()

    def __str__(self):
        return self.title or f"Expense for {self.user.username}"