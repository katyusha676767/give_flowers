from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render
from django.db.models import Sum, Count
from django.db.models.functions import TruncDay
from django.utils import timezone
from datetime import timedelta
import json
from .models import Order, BouquetOrderRelation, Bouquet

@staff_member_required
def sales_dashboard(request):
    today = timezone.now().date()
    month_start = today.replace(day=1)
    last_30_days = today - timedelta(days=29)  # ← определяем первым

    # Выручка (только доставленные)
    revenue_today = Order.objects.filter(
        order_date__date=today,
        order_status='Доставлен'
    ).aggregate(total=Sum('total_price'))['total'] or 0

    revenue_month = Order.objects.filter(
        order_date__date__gte=month_start,
        order_status='Доставлен'
    ).aggregate(total=Sum('total_price'))['total'] or 0

    revenue_all = Order.objects.filter(
        order_status='Доставлен'
    ).aggregate(total=Sum('total_price'))['total'] or 0

    # Заказы по статусам
    orders_by_status = Order.objects.values('order_status').annotate(
        count=Count('id')
    )

    # Топ-5 букетов
    top_bouquets = BouquetOrderRelation.objects.values(
        'bouquet__title'
    ).annotate(
        orders_count=Count('id')
    ).order_by('-orders_count')[:5]

    # График выручки — только доставленные
    daily_revenue = Order.objects.filter(
        order_date__date__gte=last_30_days,
        order_status='Доставлен'
    ).annotate(
        day=TruncDay('order_date')
    ).values('day').annotate(
        total=Sum('total_price')
    ).order_by('day')

    # График заказов — все
    daily_orders = Order.objects.filter(
        order_date__date__gte=last_30_days
    ).annotate(
        day=TruncDay('order_date')
    ).values('day').annotate(
        count=Count('id')
    ).order_by('day')

    # Формируем данные для графиков
    chart_labels = []
    chart_revenue = []
    chart_orders = []

    revenue_dict = {item['day'].date(): item for item in daily_revenue}
    orders_dict  = {item['day'].date(): item for item in daily_orders}

    for i in range(30):
        day = last_30_days + timedelta(days=i)
        chart_labels.append(day.strftime('%d.%m'))
        rev  = revenue_dict.get(day)
        ord_ = orders_dict.get(day)
        chart_revenue.append(float(rev['total']) if rev else 0)
        chart_orders.append(ord_['count'] if ord_ else 0)

    context = {
        'revenue_today': revenue_today,
        'revenue_month': revenue_month,
        'revenue_all': revenue_all,
        'orders_by_status': orders_by_status,
        'top_bouquets': top_bouquets,
        'chart_labels': json.dumps(chart_labels),
        'chart_revenue': json.dumps(chart_revenue),
        'chart_orders': json.dumps(chart_orders),
        'title': 'Статистика продаж',
    }
    return render(request, 'store/sales_dashboard.html', context)