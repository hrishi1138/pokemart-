# shop/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # We will add more URLs here soon
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    
    # Regular URLs
    path('manage-cards/', views.manage_cards_view, name='manage_cards'),
    path('manage-cards/add/', views.card_create_view, name='add_card'),
    path('manage-cards/edit/<int:pk>/', views.card_update_view, name='edit_card'),
    path('manage-cards/delete/<int:pk>/', views.card_delete_view, name='delete_card'),
    path('sell/', views.sell_card_view, name='sell_card'),
    path('category/add/', views.create_category_view, name='create_category'),
    path('category/<slug:category_slug>/', views.view_category_view, name='view_category'),
    path('listing/<int:pk>/', views.listing_detail_view, name='listing_detail'),
    path('listing/<int:pk>/buy/', views.buy_listing_view, name='buy_listing'),
    path('profile/<str:username>/', views.profile_view, name='profile'),
    path('events/', views.event_list_view, name='event_list'),
    path('events/<int:pk>/', views.event_detail_view, name='event_detail'),
    path('events/<int:pk>/apply/', views.event_apply_view, name='event_apply'),
    path('review/', views.website_review_create_view, name='website_review_create'),
]