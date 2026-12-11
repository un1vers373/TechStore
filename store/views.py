import stripe
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .cart import Cart
from .forms import ProductForm, OrderCreateForm, UserRegisterForm
from .models import Category, Product, Order, OrderItem


def is_admin(user):
    return user.is_authenticated and user.is_staff


def home(request):
    categories = Category.objects.all()
    popular_products = Product.objects.filter(is_popular=True)[:8]
    if not popular_products.exists():
        popular_products = Product.objects.all()[:8]
    return render(request, 'store/home.html', {
        'categories': categories,
        'popular_products': popular_products,
    })


def catalog(request):
    categories = Category.objects.all()
    products = Product.objects.select_related('category').all()

    category_slug = request.GET.get('category')
    query = request.GET.get('q')
    active_category = None

    if category_slug:
        active_category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=active_category)

    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(short_description__icontains=query) |
            Q(description__icontains=query)
        )

    return render(request, 'store/catalog.html', {
        'categories': categories,
        'products': products,
        'active_category': active_category,
        'query': query or '',
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    related_products = Product.objects.filter(category=product.category).exclude(id=product.id)[:4]
    return render(request, 'store/product_detail.html', {
        'product': product,
        'related_products': related_products,
    })


@user_passes_test(is_admin)
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Товар «{product.name}» успешно добавлен!')
            return redirect('product_detail', slug=product.slug)
    else:
        form = ProductForm()
    return render(request, 'store/product_form.html', {
        'form': form,
        'title': 'Добавить новый товар',
        'button_text': 'Создать товар',
    })


@user_passes_test(is_admin)
def product_update(request, slug):
    product = get_object_or_404(Product, slug=slug)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Товар «{product.name}» обновлён!')
            return redirect('product_detail', slug=product.slug)
    else:
        form = ProductForm(instance=product)
    return render(request, 'store/product_form.html', {
        'form': form,
        'title': f'Редактировать: {product.name}',
        'button_text': 'Сохранить изменения',
        'product': product,
    })


@user_passes_test(is_admin)
def product_delete(request, slug):
    product = get_object_or_404(Product, slug=slug)
    if request.method == 'POST':
        name = product.name
        product.delete()
        messages.warning(request, f'Товар «{name}» удалён из каталога.')
        return redirect('catalog')
    return render(request, 'store/product_confirm_delete.html', {'product': product})


def cart_detail(request):
    cart = Cart(request)
    return render(request, 'store/cart.html', {'cart': cart})


@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    try:
        quantity = int(request.POST.get('quantity', 1))
    except (ValueError, TypeError):
        quantity = 1
    override = request.POST.get('override') == 'true'
    cart.add(product=product, quantity=quantity, override_quantity=override)
    messages.success(request, f'Корзина обновлена: «{product.name}».')
    return redirect(request.META.get('HTTP_REFERER', 'cart_detail'))


@require_POST
def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.info(request, f'«{product.name}» удалён из корзины.')
    return redirect('cart_detail')


def checkout(request):
    cart = Cart(request)
    if len(cart) == 0:
        messages.warning(request, 'Ваша корзина пуста.')
        return redirect('catalog')

    initial_data = {}
    if request.user.is_authenticated:
        initial_data = {
            'full_name': f'{request.user.first_name} {request.user.last_name}'.strip() or request.user.username,
            'email': request.user.email,
        }

    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            if not settings.STRIPE_SECRET_KEY:
                messages.error(request, 'Не задан STRIPE_SECRET_KEY в файле .env.')
                return redirect('checkout')

            stripe.api_key = settings.STRIPE_SECRET_KEY

            order = form.save(commit=False)
            if request.user.is_authenticated:
                order.user = request.user
            order.total_amount = cart.get_total_price()
            order.save()

            line_items = []
            for item in cart:
                product = item['product']
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    product_name=product.name,
                    price=item['price'],
                    quantity=item['quantity'],
                )
                line_items.append({
                    'price_data': {
                        'currency': 'usd',
                        'unit_amount': int(item['price'] * 100),
                        'product_data': {
                            'name': product.name,
                            'description': product.short_description[:200],
                        },
                    },
                    'quantity': item['quantity'],
                })

            try:
                success_url = request.build_absolute_uri(reverse('payment_success')) + f'?order_id={order.id}'
                cancel_url = request.build_absolute_uri(reverse('payment_cancel')) + f'?order_id={order.id}'

                checkout_session = stripe.checkout.Session.create(
                    payment_method_types=['card'],
                    line_items=line_items,
                    mode='payment',
                    customer_email=order.email,
                    client_reference_id=str(order.id),
                    metadata={'order_id': str(order.id)},
                    success_url=success_url,
                    cancel_url=cancel_url,
                )
                order.stripe_session_id = checkout_session.id
                order.save()
                return redirect(checkout_session.url, code=303)

            except Exception as e:
                messages.error(request, f'Ошибка Stripe при создании платежа: {e}')
                return redirect('checkout')
    else:
        form = OrderCreateForm(initial=initial_data)

    return render(request, 'store/checkout.html', {
        'cart': cart,
        'form': form,
    })


def payment_success(request):
    cart = Cart(request)
    cart.clear()
    order_id = request.GET.get('order_id')
    order = Order.objects.filter(id=order_id).first() if order_id else None
    return render(request, 'store/payment_success.html', {'order': order})


def payment_cancel(request):
    order_id = request.GET.get('order_id')
    order = Order.objects.filter(id=order_id).first() if order_id else None
    return render(request, 'store/payment_cancel.html', {'order': order})


@csrf_exempt
@require_POST
def stripe_webhook(request):
    stripe.api_key = settings.STRIPE_SECRET_KEY
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE', '')
    endpoint_secret = settings.STRIPE_WEBHOOK_SECRET

    try:
        event = stripe.Webhook.construct_event(payload, sig_header, endpoint_secret)
    except ValueError:
        return HttpResponse(status=400)
    except stripe.error.SignatureVerificationError:
        return HttpResponse(status=400)

    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        order_id = session.get('metadata', {}).get('order_id') or session.get('client_reference_id')

        if order_id:
            try:
                order = Order.objects.get(id=int(order_id))
                if order.status != 'paid':
                    order.status = 'paid'
                    order.save()
                    for item in order.items.all():
                        if item.product and item.product.stock >= item.quantity:
                            item.product.stock -= item.quantity
                            item.product.save()
            except Order.DoesNotExist:
                pass

    return HttpResponse(status=200)


def register_view(request):
    if request.user.is_authenticated:
        return redirect('profile')
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Добро пожаловать в TechStore, {user.username}!')
            return redirect('profile')
    else:
        form = UserRegisterForm()
    return render(request, 'users/register.html', {'form': form})


@login_required
def profile_view(request):
    orders = Order.objects.filter(user=request.user).prefetch_related('items')
    return render(request, 'users/profile.html', {'orders': orders})
