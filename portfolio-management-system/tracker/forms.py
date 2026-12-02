from django import forms
from .models import Transaction

class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ["symbol", "side", "quantity", "price", "traded_on"]
        widgets = {"traded_on": forms.DateInput(attrs={"type": "date"})}

    def clean_symbol(self):
        return self.cleaned_data["symbol"].strip().upper()
