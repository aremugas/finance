from itertools import chain
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.http import JsonResponse

from .forms import RegisterForm, TransactionForm, ExpenseForm, CategoryForm, UpdateForm
from .models import Transaction, Expense, Category


# ------------------- Authentication Views  C:\Users\USER\Downloads\DJANGO PWD\app\templates\app\general\dashboard.html-------------------

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return JsonResponse({'success': True})

    return redirect('index')


def log_in(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        authenticated_user = authenticate(request, username=username, password=password)

        if authenticated_user is not None:
            login(request, authenticated_user)
            return JsonResponse({'success': True})

        return JsonResponse({'success': False, 'password_error': 'Invalid username or password!'})

    return redirect('index')


@login_required
def log_out(request):
    logout(request)
    return redirect('index')


def index(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    register_form = RegisterForm()
    login_form = AuthenticationForm()

    context = {
        'register_form': register_form,
        'login_form': login_form,
    }
    return render(request, 'app/general/index.html', context)


# ------------------- Dashboard -------------------

@login_required
def dashboard(request):
    months = [
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ]

    transaction_form = TransactionForm()
    expense_form = ExpenseForm()
    category_form = CategoryForm()
    update_form = UpdateForm()

    transaction_monthly_data = {month: 0 for month in months}
    expenses_monthly_data = {month: 0 for month in months}

    # Transactions
    transactions = Transaction.objects.filter(user=request.user)
    for transaction in transactions:
        month = transaction.date.strftime('%B')
        transaction_monthly_data[month] += transaction.amount
    transaction_data = [float(y) for y in transaction_monthly_data.values()]

    # Expenses
    expenses = Expense.objects.filter(user=request.user)
    for expense in expenses:
        month = expense.date.strftime('%B')
        expenses_monthly_data[month] += expense.amount
    expense_data = [float(y) for y in expenses_monthly_data.values()]

    # Combined records
    combined_records = list(chain(transactions, expenses))
    sorted_records = sorted(combined_records, key=lambda x: x.created_at)

    categories = Category.objects.filter(user=request.user)

    context = {
        'transaction_data': transaction_data,
        'expenses_data': expense_data,
        'total_transactions': sum(transaction_data),
        'total_expenses': abs(sum(expense_data)),
        'current_balance': sum(transaction_data) - sum(expense_data),
        'months': months,
        'transaction_form': transaction_form,
        'expense_form': expense_form,
        'category_form': category_form,
        'update_form': update_form,
        'transactions': transactions,
        'expenses': expenses,
        'categories': categories,
        'sorted_records': sorted_records,
    }

    return render(request, 'app/general/dashboard.html', context)


# ------------------- Transactions -------------------

@login_required
def create_transaction(request):
    if request.method == 'POST':
        form = TransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = request.user
            transaction.save()
            return JsonResponse({'success': True})

        return JsonResponse({'success': False})


@login_required
def delete_transaction(request, transaction_id):
    if request.method == 'DELETE':
        transaction = Transaction.objects.filter(id=transaction_id, user=request.user).last()
        if transaction:
            transaction.delete()
            return JsonResponse({'success': True})

    return redirect('dashboard')


# ------------------- Expenses -------------------

@login_required
def create_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return JsonResponse({'success': True})

        return JsonResponse({'success': False})


@login_required
def delete_expense(request, expense_id):
    if request.method == 'DELETE':
        expense = Expense.objects.filter(id=expense_id, user=request.user).last()
        if expense:
            expense.delete()
            return JsonResponse({'success': True})

    return redirect('dashboard')


# ------------------- Categories -------------------

@login_required
def create_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save(commit=False)
            category.user = request.user
            category.save()
    return redirect('dashboard')


@login_required
def delete_category(request, category_id):
    if request.method == 'DELETE':
        category = Category.objects.filter(id=category_id, user=request.user).last()
        if category:
            category.delete()
            return JsonResponse({'success': True})

    return redirect('dashboard')


# ------------------- Update Records -------------------

@login_required
def update_record(request, record_type, record_id):
    if request.method == 'POST':
        form = UpdateForm(request.POST)

        if record_type == 'transaction':
            get_transaction = Transaction.objects.filter(id=record_id, user=request.user).last()
            if form.is_valid() and get_transaction:
                get_transaction.amount = form.cleaned_data['amount']
                get_transaction.category = form.cleaned_data['category']
                get_transaction.description = form.cleaned_data['description']
                get_transaction.save()

        elif record_type == 'expense':
            get_expense = Expense.objects.filter(id=record_id, user=request.user).last()
            if form.is_valid() and get_expense:
                get_expense.amount = form.cleaned_data['amount']
                get_expense.category = form.cleaned_data['category']
                get_expense.description = form.cleaned_data['description']
                get_expense.save()

        return redirect('dashboard')


# def index(request):
#     return render(request, 'app/general/index.html')
