from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from .models import Product,CartItem
from django.shortcuts import render, get_object_or_404
from django.db.models import Sum
from django.urls import reverse
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
import numpy as np
from sklearn.linear_model import LinearRegression
import io
import base64


# Create your views here.

def home(request):
    return render(request,'home.html')

def signup_1(request):
    error=''
    if request.method=="POST":
        a=request.POST
        name=a.get('name')
        email=a.get('email')
        pass1=a.get('pass1')
        pass2=a.get('pass2')
            # return render(request,'signup.html',{'error':'password not matching'})
        if not name:
            error='username requird'
        elif  any(letter.isdigit() for letter in name):
            error='username should not cantain digit'
        elif len(name)<4:
            error='username is too short at least 5 charcter requird'
        elif User.objects.filter(username=name).exists():
            error='username already taken'
        elif not email:
            error='email requird'
        elif User.objects.filter(email=email).exists():
            error='email already taken'
        elif not pass1:
            error='password is required'
        elif len(pass1)<6:
            error='password is too short at least 7 charecter is requird'
        elif pass1!=pass2:
            error='password not matching'
        else:
            user=User.objects.create_user(
                username=name,
                email=email,
                password=pass1
            )
            user.save()
            return redirect('login')
            
    return render(request,'signup.html',{'error':error})

def login_1(request):
    error=''
    if request.method=='POST':
        a=request.POST
        name=a.get('name')
        pass1=a.get('pass1')
        user=authenticate(request,username=name,password=pass1)
        if user:
            login(request,user)
            return redirect('cashier')
        else:
            error='invalid username or password'

    return render(request,'login.html',{'error':error})


def feature(request):
    return render(request,'feature.html')

def contact(request):
    return render(request,'contact.html')

def cashier(request):
    low_error=''
    if not request.user.is_authenticated:
        return redirect('login')
    else:
        product=Product.objects.filter(relation=request.user)[:9]
        product1=Product.objects.filter(relation=request.user)
        low_stock=product1.filter(stock__lt=15)
        low_error=low_stock.count()
        if low_error:
            low_stock=','.join(low_stock.values_list('name',flat=True))
        # if low_stock.exists():
        #     low_error=f'You have {low_stock} product with low stock'
    return render(request,'cashier.html',{'product':product,'low_error':low_error,'low_stock':low_stock})





def cart_method(request, id):
    product = get_object_or_404(Product, id=id)
    action = request.POST.get('action', 'add')
    cart = request.session.get("cart", {})
    pid = str(product.id)
    msg=None
    if action == "add":
        if pid in cart:
            cart[pid]['quantity'] += 1
        else:
            cart[pid] = {
                'name': product.name,
                'price': float(product.selling_price),
                'quantity': 1
            }
        msg='Item added to cart successfully'
    elif action == "increase" and pid in cart:
        cart[pid]['quantity'] += 1

    elif action == "decrease" and pid in cart:
        cart[pid]['quantity'] -= 1
        if cart[pid]['quantity'] <= 0:
            del cart[pid]

    elif action == "remove" and pid in cart:
        del cart[pid]

    request.session['cart'] = cart
    request.session.modified = True

    cart_items = []
    total = 0
    for pid, item in cart.items():
        total_price = item['price'] * item['quantity']
        total += total_price
        cart_items.append({
            'id': pid,
            'name': item['name'],
            'price': item['price'],
            'quantity': item['quantity'],
            'total_price': total_price
        })
        
    return render(request, "partial/cart_list.html", {
        "cart_items": cart_items,
        "cart_total": total,
        'msg': msg
    })


def save_cart(request):
    if request.method == "POST":
        for key in request.POST:
            if key.startswith("name_"):
                index = key.split("_")[1]
                name = request.POST.get(f"name_{index}")
                quantity = request.POST.get(f"quantity_{index}")
                total_price = request.POST.get(f"total_price_{index}")

                CartItem.objects.create(
                    user=request.user,
                    product_name=name,
                    quantity=int(quantity),
                    total_price=float(total_price)
                )

        # Clear session cart if needed
        request.session['cart'] = {}
        request.session.modified = True

    return redirect('cashier')


def Owner_signup(request):
    error=''
    if request.method=='POST':
        a=request.POST
        name=a.get('name')
        pass1=a.get('pass1')
        user=authenticate(request,username=name,password=pass1)
        if user:
            login(request,user)
            return redirect('owner_dashboard')
        else:
            error='invalid username or password'
    return render(request,'owner_signup.html')

def owner_dashboard(request):
    low_error=''
    total_sold='0'
    if not request.user.is_authenticated:
        return redirect('login')
    else:
        product=Product.objects.filter(relation=request.user)

        low_stock=product.filter(stock__lt=15)
        low_error=low_stock.count()
        if low_error:
            low_stock=','.join(low_stock.values_list('name',flat=True))
    sold_products=CartItem.objects.filter(user=request.user).aggregate(total_sold=Sum('quantity'))
    cart=CartItem.objects.filter(user=request.user)
    cart_items = cart.order_by('created_at')

    dates = [item.created_at for item in cart_items]
    prices = [item.total_price for item in cart_items]

    if len(prices) >=1:
        X = np.array(range(len(dates))).reshape(-1, 1)
        y = np.array(prices)

        model = LinearRegression()
        model.fit(X, y)

        future_X = np.array(range(len(dates) + 5)).reshape(-1, 1)
        future_y = model.predict(future_X)

        plt.figure(figsize=(6, 3))
        plt.plot(dates, prices, marker='o', label='Actual Sales')
        plt.plot(
            dates + [dates[-1]] * 5,
            future_y,
            linestyle='dashed',
            label='Predicted Sales'
        )
        plt.xlabel('Date')
        plt.ylabel('Total Price')
        plt.title('Sales Prediction')
        plt.legend()
        plt.xticks(rotation=45)

        buffer = io.BytesIO()
        plt.tight_layout()
        plt.savefig(buffer, format='png')
        plt.close()
        buffer.seek(0)

        image_png = buffer.getvalue()
        graph = base64.b64encode(image_png).decode('utf-8')
        buffer.close()
    else:
        graph = None
    return render(request,'owner_dashboard.html',{
        'product':product,
        'low_error':low_error,
        'low_stock':low_stock,
        'sold_products':sold_products['total_sold'],
        'graph': graph
        })

def add_product(request):
    error=''
    if request.method=='POST':
        a=request.POST
        product_name=a.get('name')
        product_descrition=a.get('name_d')
        category=a.get('category')
        selling_price=a.get('price')
        purchase_price=a.get('purchase_price')
        quantity=a.get('stock')
        image=request.FILES.get('image')
        product=Product(
            relation=request.user,
            name=product_name,
            discription=product_descrition,
            category=category,
            selling_price=selling_price,
            purchase_price=purchase_price,
            stock=quantity,
            image=image
        )
        product.save()
        error='Product added is successfully'
        return redirect('owner_dashboard')
    return render(request,'add-products.html',{'error':error})

def total_product(request):
    product=Product.objects.filter(relation=request.user)
    return render(request,'total_products.html',{'product':product})


def delet_products(request,id):
    product=get_object_or_404(Product,relation=request.user,id=id)
    product.delete()
    return redirect(reverse('total_products'))

def update_product(request,id):
    product=get_object_or_404(Product,relation=request.user,id=id)
    error=''
    if request.method=='POST':
        a=request.POST
        product_name=a.get('name')
        product_descrition=a.get('name_d')
        category=a.get('category')
        selling_price=a.get('price')
        purchase_price=a.get('purchase_price')
        quantity=a.get('stock')
        image=request.FILES.get('image')
        product=Product(
            relation=request.user,
            name=product_name,
            discription=product_descrition,
            category=category,
            selling_price=selling_price,
            purchase_price=purchase_price,
            stock=quantity,
            image=image
        )
        product.save()
        error='Product added is successfully'
        return redirect(reverse('total_products'))
    return render(request,'update_products.html',{'error':error,'i':product})
    



def product_search(request):
    product = Product.objects.filter(relation=request.user)  # default: all products
    if request.method == 'POST':
        q = request.POST.get('q', '')
        if q:
            product = product.filter(name__icontains=q)
    return render(request, 'cashier.html', {'product': product})
def product_searchowner(request):
    product = Product.objects.filter(relation=request.user)  # default: all products
    if request.method == 'POST':
        q = request.POST.get('q', '')
        if q:
            product = product.filter(name__icontains=q)
    return render(request, 'total_products.html', {'product': product})
   
def cashier_total_product(request):
    product=Product.objects.filter(relation=request.user)
    return render(request,'cashier-total-products.html',{'product':product})

def sold_products(request):
    sold_products=CartItem.objects.filter(user=request.user)
    total_sales = (
        sold_products
        .aggregate(total_sales=Sum('total_price'))
        .get('total_sales') or 0
    )
    return render(request,'sold_products.html',{'product':sold_products,'total_sales':total_sales})







'''#e1f1fd (light background)

#c1d8f0 (soft border/background)

#669bbc (main theme color)

#4f7d99 (hover & dark variant)'''