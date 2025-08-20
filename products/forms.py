from django import forms
from .models import Product, StockEntry, Sale, Return


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'category', 'unit']


class StockEntryForm(forms.ModelForm):
    class Meta:
        model = StockEntry
        fields = ['product', 'supplier', 'quantity', 'price_per_unit']


class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ['product', 'quantity', 'price_per_unit']


class ReturnForm(forms.ModelForm):
    class Meta:
        model = Return
        fields = ['product', 'quantity', 'reason', 'return_type']