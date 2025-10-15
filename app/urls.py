from django.urls import path
from .views import (
    index, register, log_in, log_out, dashboard,
    create_transaction, create_expense, create_category,
    update_record, delete_transaction, delete_expense, delete_category
)

urlpatterns = [
    path('', index, name='index'),
    path('register/', register, name='register'),
    path('login/', log_in, name='login'),
    path('logout/', log_out, name='logout'),
    path('dashboard/', dashboard, name='dashboard'),

    # Transactions
    path('transaction/create/', create_transaction, name='create_transaction'),
    path('transaction/delete/<int:transaction_id>/', delete_transaction, name='delete_transaction'),

    # Expenses
    path('expense/create/', create_expense, name='create_expense'),
    path('expense/delete/<int:expense_id>/', delete_expense, name='delete_expense'),

    # Categories
    path('category/create/', create_category, name='create_category'),
    path('category/delete/<int:category_id>/', delete_category, name='delete_category'),

    # Update
    path('update/<str:record_type>/<int:record_id>/', update_record, name='update_record'),
]
