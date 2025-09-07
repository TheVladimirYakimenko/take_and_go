from django.urls import path
from . import views


urlpatterns = [
    path('', views.IndexPage.as_view(), name='index'),
    path('assortment/', views.AssortmentPage.as_view(), name='assortment'),
    path('assortment/<slug:product_slug>', views.ProductPage.as_view(), name='product'),
    path('order/', views.order_page, name='order'),
    path('forum/', views.forum_page, name='forum')
]