from django.urls import path
from . import views
urlpatterns = [
    path('', views.bosh_sahifa, name='bosh_sahifa'),
    path('biz-haqimizda/', views.biz_haqimizda, name='biz_haqimizda'),
    path('aloqa/', views.aloqa, name='aloqa'),
    path('portfolio/', views.portfolio, name='portfolio'),  # Yangi
    path('kitoblar/', views.kitoblar, name='kitoblar'),  # Yangi
    
]