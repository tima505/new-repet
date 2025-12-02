from django.urls import path
from . import views
urlpatterns=[
    path('',views.tima,name='tima'),
    path('categ/<int:id>',views.tima_products, name='tima_detail'),
    path('det/<int:id>',views.tima_products3, name='tima_det'),
    
    path('register/', views.registerPage, name='register'),
    path('login/', views.login_page, name='login'),
    path('log_out/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),




]