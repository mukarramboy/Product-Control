from django.shortcuts import render, redirect
from .forms import ProductForm, StockEntryForm, SaleForm, ReturnForm
from .models import Product, Inventory, Sale
from datetime import date
from django.db.models import Sum, F
from django.utils.timezone import now, timedelta
from django.db.models.functions import TruncDate


def analysis_view(request):
    period = request.GET.get("period", "today")
    today = now().date()

    # Определяем стартовую дату по периоду
    if period == "week":
        start_date = today - timedelta(days=7)
    elif period == "month":
        start_date = today.replace(day=1)
    else:
        start_date = today

    # Фильтр продаж за период
    sales_qs = Sale.objects.filter(date__gte=start_date)

    # KPI
    total_revenue = sales_qs.aggregate(
        total=Sum(F("quantity") * F("price_per_unit"))
    )["total"] or 0

    total_sales = sales_qs.aggregate(total=Sum("quantity"))["total"] or 0
    avg_check = (total_revenue / total_sales) if total_sales else 0

    # График продаж по датам (без TruncDate, т.к. date уже DateField)
    sales_by_date = (
        sales_qs.values("date")
        .annotate(total=Sum("quantity"))
        .order_by("date")
    )
    sales_dates = [str(item["date"]) for item in sales_by_date]
    sales_values = [item["total"] for item in sales_by_date]

    # ТОП-5 товаров
    top_products_qs = (
        sales_qs.values("product__name")
        .annotate(total_qty=Sum("quantity"))
        .order_by("-total_qty")[:5]
    )
    top_products_names = [p["product__name"] for p in top_products_qs]
    top_products_quantities = [p["total_qty"] for p in top_products_qs]

    # Товары с низким остатком
    low_stock_items = Inventory.objects.filter(quantity__lt=10).select_related("product", "product__unit")

    context = {
        "total_revenue": total_revenue,
        "total_sales": total_sales,
        "avg_check": avg_check,
        "sales_dates": sales_dates,
        "sales_values": sales_values,
        "top_products_names": top_products_names,
        "top_products_quantities": top_products_quantities,
        "low_stock_items": low_stock_items,
    }
    return render(request, "inventory/analysis.html", context)


def home(request):
    products = Product.objects.all()
    inventory = Inventory.objects.all()
    today_sales = Sale.objects.filter(date=date.today())
    sales_summary_today = today_sales.values('product__name').annotate(
    total_quantity=Sum('quantity')
)
    return render(request, 'inventory/home.html', {'products': products, 'inventory': inventory, 'today_sales': today_sales, 'sales_summary_today':sales_summary_today})


def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProductForm()
    return render(request, 'inventory/form.html', {'form': form, 'title': 'Добавить Товар'})


def stock_entry(request):
    if request.method == 'POST':
        form = StockEntryForm(request.POST)
        if form.is_valid():
            entry = form.save()
            inventory, created = Inventory.objects.get_or_create(product=entry.product)
            inventory.quantity += entry.quantity
            inventory.save()
            return redirect('home')
    else:
        form = StockEntryForm()
    return render(request, 'inventory/form.html', {'form': form, 'title': 'Добавить Запась'})


def sale_entry(request):
    if request.method == 'POST':
        form = SaleForm(request.POST)
        if form.is_valid():
            sale = form.save()
            inventory = Inventory.objects.get(product=sale.product)
            inventory.quantity -= sale.quantity
            inventory.save()
            return redirect('home')
    else:
        form = SaleForm()
    return render(request, 'inventory/form.html', {'form': form, 'title': 'Зафиксировать Продажу'})


def return_entry(request):
    if request.method == 'POST':
        form = ReturnForm(request.POST)
        if form.is_valid():
            ret = form.save()
            inventory = Inventory.objects.get(product=ret.product)
            inventory.quantity += ret.quantity
            inventory.save()
            return redirect('home')
    else:
        form = ReturnForm()
    return render(request, 'inventory/form.html', {'form': form, 'title': 'Воврат'})