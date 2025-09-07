from django.shortcuts import render
from django.views.generic import ListView, DetailView, TemplateView, FormView
from .models import Product, Category, Tag
from .forms import SearchBarForm


class IndexPage(TemplateView):
    template_name = 'take_and_go/index.html'
    extra_context = {
        'recommended_products': Product.objects.order_by('-rating')[:4]
    }


class AssortmentPage(ListView):
    template_name = 'take_and_go/assortment.html'
    model = Product
    context_object_name = 'products'
    paginate_by = 12


    def get_queryset(self):
        if self.request.method == 'GET' and self.request.GET:
            dct = {}

            if self.request.GET.get('search'):
                dct['name__icontains'] = self.request.GET['search']
            if self.request.GET.get('price_min'):
                dct['price__gte'] = int(self.request.GET['price_min'])
            if self.request.GET.get('price_max'):
                dct['price__lte'] = int(self.request.GET['price_max'])
            if self.request.GET.get('category'):
                dct['category'] = int(self.request.GET['category'])
            
            return Product.objects.filter(**dct).order_by(self.request.GET.get('sorting', '-name'))
        return Product.objects.all()


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = SearchBarForm()
        get_copy = self.request.GET.copy()
        
        if 'page' in get_copy:
            del get_copy['page']

        context['query_string'] = get_copy.urlencode()

        return context


class ProductPage(DetailView):
    model = Product
    template_name = 'take_and_go/product.html'
    context_object_name = 'product'
    slug_url_kwarg = 'product_slug'


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['recommended_products'] = Product.objects.order_by('-rating')[:4]
        return context
    

def order_page(request):
    context = {
    }

    return render(
        request=request,
        template_name='take_and_go/order.html',
        context=context
        )


def forum_page(request):
    context = {
    }

    return render(
        request=request,
        template_name='take_and_go/forum.html',
        context=context
        )