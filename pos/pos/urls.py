"""
URL configuration for pos project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home,name='home'),
    path('signup/',views.signup_1,name='signup'),
    path('login/',views.login_1,name='login'),
    path('feature/',views.feature,name='feature'),
    path('contact/',views.contact,name='contact'),
    path('cashier/',views.cashier,name='cashier'),
    path('owner_signup/',views.Owner_signup,name='owner_signup'),
    path('owner_dashboard/',views.owner_dashboard,name='owner_dashboard'),
    path('add-product/',views.add_product,name='add-product'),
    path('cart-method/<int:id>',views.cart_method,name='cart'),
    path('cart-save/',views.save_cart,name='save_cart'),
    path('total-products/',views.total_product,name='total_products'),
    path('Delete-products/<int:id>/',views.delet_products,name='delete_products'),
    path('update-products/<int:id>/',views.update_product,name='update_products'),
    path('search-products/',views.product_search,name='product_search'),
    path('search-products-owner/',views.product_searchowner,name='product_searchowner'),
    path('cashier-total-products/',views.cashier_total_product,name='product_cashier'),
    path('sold-products/',views.sold_products,name='sold_products'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
