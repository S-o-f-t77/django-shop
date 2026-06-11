from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView

from blog.models import BannerModel
from products.models import ProductModel, CategoryModel, BrandModel, SizeModel, ColorModel


class HomeListView(ListView):
    template_name = 'index.html'
    queryset = ProductModel.objects.order_by('-pk')[:6]
    context_object_name = 'products'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['categories'] = CategoryModel.objects.order_by('-pk')[:3]
        context['banner'] = BannerModel.objects.order_by('-pk').first()

        return context


class ProductListView(ListView):
    template_name = 'shop.html'
    context_object_name = 'products'
    paginate_by = 12

    def get_queryset(self):
        qs = ProductModel.objects.all()
        q = self.request.GET.get('q')

        if q:
            qs = qs.filter(name__icontains=q)

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = CategoryModel.objects.all()
        context['brands'] = BrandModel.objects.all()
        context['sizes'] = SizeModel.objects.all()
        context['colors'] = ColorModel.objects.all()
        return context


class ProductDetailView(DetailView):
    template_name = 'shop-single.html'
    model = ProductModel
    context_object_name = 'product'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        obj = self.get_object()
        context['related_products'] = obj.category.products.order_by('-pk').exclude(pk=obj.pk)[:8]
        return context


# ==================== Wishlist & Cart ====================

@login_required
def create_wishlist(request, pk):
    product = get_object_or_404(ProductModel, pk=pk)
    if request.user in product.wishlist.all():
        product.wishlist.remove(request.user)
    else:
        product.wishlist.add(request.user)
    product.save()
    return redirect(request.GET.get('next', '/'))


@login_required
def wishlist_list(request):
    context = {'products': request.user.wishlist.all()}
    return render(request, 'wishlist.html', context)


@login_required
def delete_wishlist(request, pk):
    product = get_object_or_404(ProductModel, pk=pk)
    if request.user in product.wishlist.all():
        product.wishlist.remove(request.user)
    product.save()
    return redirect(request.GET.get('next', '/'))


@login_required
def create_cart(request, pk):
    product = get_object_or_404(ProductModel, pk=pk)
    if request.user in product.cart.all():
        product.cart.remove(request.user)
    else:
        product.cart.add(request.user)
    product.save()
    return redirect(request.GET.get('next', '/'))


@login_required
def cart_list(request):
    context = {
        'products': request.user.cart.all(),
        'related': ProductModel.objects.order_by('-pk')[:6]
    }
    return render(request, 'cart.html', context)


@login_required
def delete_cart(request, pk):
    product = get_object_or_404(ProductModel, pk=pk)
    if request.user in product.cart.all():
        product.cart.remove(request.user)
    product.save()
    return redirect(request.GET.get('next', '/'))