from django.contrib import admin
from .models import Transaction
@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ("symbol", "side", "quantity", "price", "traded_on")
    list_filter = ("side", "symbol")
    search_fields = ("symbol",)
