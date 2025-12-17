import json
from django.shortcuts import render
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin # Imported Mixin
from django.views.generic import TemplateView
from inventory.models import Stock
from transactions.models import SaleBill, PurchaseBill

class HomeView(LoginRequiredMixin, View): # Added Mixin
    template_name = "home.html"
    login_url = 'login' 

    def get(self, request):
        MAX_STOCK = 1000

        # OPTIONAL: Limit to top 10 items so the chart doesn't break with too much data
        stock_queryset = Stock.objects.filter(is_deleted=False).order_by('-quantity')[:10]

        labels = [item.name for item in stock_queryset]
        data = [item.quantity for item in stock_queryset]

        # Fetch recent sales and purchases
        recent_sales = SaleBill.objects.order_by('-time')[:3]
        recent_purchases = PurchaseBill.objects.order_by('-time')[:3]

        context = {
            'labels': json.dumps(labels),
            'data': json.dumps(data),
            'sales': recent_sales,
            'purchases': recent_purchases,
            'MAX_STOCK': MAX_STOCK,
        }

        return render(request, self.template_name, context)

class AboutView(TemplateView):
    template_name = "about.html"