from django.shortcuts import render, redirect, redirect, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import CustomUser, Bouquet, Review, Order, BouquetOrderRelation, DeliveryDetail, BouquetCategory, BouquetCategoryRelation
from django.contrib.auth import login
from .forms import RegisterForm, CheckoutForm
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.views import redirect_to_login
import json

def checkout(request):
    if request.method == 'POST':
        date_final = request.POST.get('delivery_date_final', '')

        if date_final == 'asap' or date_final == '':
            # Ближайшее время — например, +2 часа от текущего
            from datetime import datetime, timedelta
            delivery_dt = datetime.now() + timedelta(hours=2)
        else:
            from datetime import datetime
            delivery_dt = datetime.strptime(date_final, '%Y-%m-%dT%H:%M')


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) 
            return redirect("bouquets") 
    else:
        form = RegisterForm()
    return render(request, "store/register.html", {"form": form})

def bouquets(request):
    search_query = request.GET.get('search', '')
    sort_option = request.GET.get('sort', '')
    sort_category = request.GET.get('category', '')

    categories = BouquetCategory.objects.all()
    bouquets = Bouquet.objects.all().order_by('title')

    if sort_category:
        bouquets = bouquets.filter(
            bouquetcategoryrelation__bouquet_category_id=sort_category
        ).distinct()

    if search_query:
        bouquets = bouquets.filter(title__icontains=search_query)

    if sort_option == 'price_asc':
        bouquets = bouquets.order_by('price')
    elif sort_option == 'price_desc':
        bouquets = bouquets.order_by('-price')

    paginator = Paginator(bouquets, 12)
    page = request.GET.get('page')
    
    try:
        page_obj = paginator.page(page)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)
        
    popular_bouquets = Bouquet.objects.filter(is_popular=True)[:8 ]
    
    return render(request, 'store/bouquets.html', {
        'bouquets_p': page_obj,
        'popular_bouquets': popular_bouquets,
        'search_query': search_query,
        'current_sort': sort_option,
        'current_category': sort_category,
        'categories': categories,
    })
   
def home(request):
    bouquets = Bouquet.objects.all()
    return render(request, 'store/home.html', {'bouquets': bouquets,})

def cart_view(request):
    return render(request, 'store/cart.html')

@csrf_exempt
def cart_api(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        ids = data.get('ids', [])
        bouquets = Bouquet.objects.filter(id__in=ids)

        result = []
        for b in bouquets:
            result.append({
                'id': b.id,
                'title': b.title,
                'price': b.price,
                'photo': b.photo.url if b.photo else '/static/images/placeholder.png',
                'compound': b.compound
            })

        return JsonResponse({'bouquets': result})
    return JsonResponse({'error': 'Invalid request'}, status=400)

def bouquet_card(request, bouquet_id):
    bouquet = get_object_or_404(Bouquet, id=bouquet_id)
    reviews = Review.objects.filter(bouquet=bouquet).order_by('-created_at')
    return render(request, 'store/bouquet_card.html', {
        'bouquet': bouquet,
        'reviews': reviews
    })

@login_required
def add_review(request):
    if request.method == 'POST':
        bouquet_id = request.POST.get('bouquet_id')
        bouquet = get_object_or_404(Bouquet, id=bouquet_id)
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        
        Review.objects.create(
            bouquet=bouquet,
            user=request.user,
            rating=rating,
            comment=comment
        )
        return redirect('bouquet_card', bouquet_id=bouquet.id)
    
    return redirect('bouquets')

@login_required(login_url='/accounts/login/')
def checkout_view(request):
    if request.method == 'POST':
        form = CheckoutForm(request.POST)

        if form.is_valid():
            from datetime import datetime, timedelta

            date_final = request.POST.get('delivery_date_final', 'asap')

            if date_final == 'asap' or date_final == '':
                delivery_dt = datetime.now() + timedelta(hours=2)
            else:
                try:
                    delivery_dt = datetime.strptime(date_final, '%Y-%m-%dT%H:%M')
                except ValueError:
                    delivery_dt = datetime.now() + timedelta(hours=2)

            cart_ids = request.POST.get("cart_ids", "")
            id_list = [int(i) for i in cart_ids.split(",") if i.isdigit()]
            bouquets = Bouquet.objects.filter(id__in=id_list)

            total_price = sum(b.price for b in bouquets)

            order = Order.objects.create(
                user=request.user,
                quantity=len(id_list),
                total_price=total_price,
                payment_type=form.cleaned_data['payment_type']
            )

            if form.cleaned_data['delivery_type'] == 'delivery':
                delivery = DeliveryDetail.objects.create(
                    order=order,
                    address=form.cleaned_data['delivery_address'],
                    delivery_date=delivery_dt,
                )
            else:
                print("=== PICKUP SELECTED, NO DELIVERY DETAIL ===")

            for bouquet in bouquets:
                BouquetOrderRelation.objects.create(order=order, bouquet=bouquet)

            response = redirect('order_success')
            response.set_cookie('clear_cart', 'true')
            return response
        else:
            print("=== FORM IS INVALID, NOT SAVING ===")
    else:
        form = CheckoutForm()

    return render(request, 'store/checkout.html', {'form': form})

