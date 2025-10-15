from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import Transaction, Expense, Category


class RegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['amount', 'source', 'category', 'date_received', 'description']


class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['amount', 'category', 'date_incurred', 'description', 'receipt_image']


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'type']


# ✅ Use Form instead of ModelForm since you update multiple models
class UpdateForm(forms.Form):
    amount = forms.DecimalField(max_digits=10, decimal_places=2, required=True)
    category = forms.ModelChoiceField(
        label='Category',
        queryset=Category.objects.all(),
        required=True
    )
    description = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 3}),
        label="Description",
        required=True
    )
