from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    # Card URLs
    path('cards/', views.card_list, name='card_list'),
    path('cards/add/', views.card_add, name='card_add'),
    path('cards/<int:pk>/edit/', views.card_edit, name='card_edit'),
    path('cards/<int:pk>/delete/', views.card_delete, name='card_delete'),
    
    # Category URLs
    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.category_add, name='category_add'),
    path('categories/<int:pk>/edit/', views.category_edit, name='category_edit'),
    path('categories/<int:pk>/delete/', views.category_delete, name='category_delete'),
    
    # Listing URLs
    path('listings/', views.listing_list, name='listing_list'),
    path('listings/add/', views.listing_add, name='listing_add'),
    path('listings/<int:pk>/edit/', views.listing_edit, name='listing_edit'),
    path('listings/<int:pk>/delete/', views.listing_delete, name='listing_delete'),
    
    # Event URLs
    path('events/', views.event_list, name='event_list'),
    path('events/add/', views.event_add, name='event_add'),
    path('events/<int:pk>/edit/', views.event_edit, name='event_edit'),
    path('events/<int:pk>/delete/', views.event_delete, name='event_delete'),
    
    # Complaint URLs
    path('complaints/', views.complaint_list, name='complaint_list'),
    path('complaints/<int:pk>/edit/', views.complaint_edit, name='complaint_edit'),
    path('complaints/<int:pk>/delete/', views.complaint_delete, name='complaint_delete'),
    
    # Review URLs
    path('reviews/', views.review_list, name='review_list'),
    path('reviews/<int:pk>/delete/', views.review_delete, name='review_delete'),
    
    # Order URLs
    path('orders/', views.order_list, name='order_list'),
    path('orders/<int:pk>/delete/', views.order_delete, name='order_delete'),
    
    # User URLs
    path('users/', views.user_list, name='user_list'),
    
    # Website Review URLs
    path('website-reviews/', views.website_review_list, name='website_review_list'),
    path('website-reviews/<int:pk>/reply/', views.website_review_reply, name='website_review_reply'),
    path('website-reviews/<int:pk>/delete/', views.website_review_delete, name='website_review_delete'),
]
