from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponse
from .models import Transaction
from .forms import TransactionForm
from .analytics import holdings_summary, allocation_chart

def dashboard(request):
    form = TransactionForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Transaction saved.")
        return redirect("dashboard")
    holdings, invested = holdings_summary(Transaction.objects.all())
    chart = allocation_chart(holdings)
    return render(request, "tracker/dashboard.html", {
        "form": form, "transactions": Transaction.objects.all()[:20],
        "holdings": holdings, "invested": round(invested, 2), "chart": chart,
    })

def delete_transaction(request, pk):
    item = get_object_or_404(Transaction, pk=pk)
    if request.method == "POST":
        item.delete()
        messages.success(request, "Transaction deleted.")
    return redirect("dashboard")

def quote(request):
    symbol = request.GET.get("symbol", "").strip().upper()
    result = None
    error = None
    if symbol:
        try:
            import yfinance as yf
            info = yf.Ticker(symbol).fast_info
            price = info.get("last_price")
            if price is None:
                error = "No quote returned. Check the ticker or try again later."
            else:
                result = {"symbol": symbol, "price": round(float(price), 2), "currency": info.get("currency", "")}
        except Exception:
            error = "Market data is unavailable right now. Transaction tracking still works."
    return render(request, "tracker/quote.html", {"symbol": symbol, "result": result, "error": error})
