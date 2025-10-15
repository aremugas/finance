# from django.db import models

# from django.contrib.auth.models import User

# # Create your models here.
# CATEGORIES = (
#     ('income', 'Income'), ('expense', 'Expense')
# )

# class Category(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     name = models.CharField(max_length=100)
#     type = models.CharField(max_length=50, choices=CATEGORIES)

#     class Meta:
#         verbose_name_plural = 'categories'

#     def __str__(self):
#         return self.name

# class Transaction(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     amount = models.DecimalField(max_digits=10, decimal_places=2)
#     source = models.CharField(max_length=100)
#     date_received = models.DateField()

#     category = models.ForeignKey ('Category', on_delete=models.SET_NULL, null=True, blank=True)
#     description = models.TextField(blank=True, null=True)

#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)

    

#     def __str__(self):
#         return f"${self.amount} - {self.source}"

# class Expense(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     amount = models.DecimalField(max_digits=64, decimal_places=2, default=0.00)
#     category = models.ForeignKey('category', on_delete=models.SET_NULL, null=True, blank=True)   
#     date_incurred = models.DateField()
#     description = models.TextField(blank=True, null=True)

#     def __str__(self):
#         return f"${self.amount} on {self.date_incurred} for {self.category}"     


from django.db import models
from django.contrib.auth.models import User

# Choices
CATEGORIES = (
    ('income', 'Income'),
    ('expense', 'Expense'),
)

class Category(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=50, choices=CATEGORIES)

    class Meta:
        verbose_name_plural = 'categories'

    def __str__(self):
        return self.name


class Transaction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    source = models.CharField(max_length=100)
    date_received = models.DateField()

    category = models.ForeignKey( 'Category', on_delete=models.SET_NULL, null=True, blank=True)
    description = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"${self.amount} - {self.source}" 


class Expense(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    date_incurred = models.DateField()
    description = models.TextField(blank=True, null=True)

    receipt_image = models.ImageField(upload_to='receipts/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"${self.amount} on {self.date_incurred} for {self.category}"
