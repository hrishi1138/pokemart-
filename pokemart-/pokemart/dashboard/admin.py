from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils.html import format_html
from shop.models import Card, Category, Listing, Order, Review, Complaint, Event


import os
from django.conf import settings


class CustomAdminSite(admin.AdminSite):
    """
    Custom Admin Site that replicates the built-in admin interface
    but allows for customization and theming.
    """
    site_header = "Pokemart Admin Dashboard"
    site_title = "Pokemart Dashboard"
    index_title = "Welcome to Pokemart Admin"

    def index(self, request, extra_context=None):
        """
        Override the index view to provide custom context with statistics.
        """
        extra_context = extra_context or {}
        
        # Get statistics
        extra_context.update({
            'total_users': User.objects.count(),
            'total_cards': Card.objects.count(),
            'total_categories': Category.objects.count(),
            'active_listings': Listing.objects.filter(is_sold=False).count(),
            'total_orders': Order.objects.count(),
            'total_reviews': Review.objects.count(),
            'total_events': Event.objects.count(),
            'unresolved_complaints': Complaint.objects.filter(is_resolved=False).count(),
        })
        
        return super().index(request, extra_context)
    
    @property
    def site_url(self):
        """Return the admin site URL."""
        return '/admin/'


# Instantiate the custom admin site with 'admin' namespace
dashboard_admin = CustomAdminSite(name='admin')


# Register Django built-in models
dashboard_admin.register(User, DjangoUserAdmin)


# Register shop models with their respective admin classes
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'image')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


class CardAdmin(admin.ModelAdmin):
    list_display = ('name', 'rarity', 'category')
    list_filter = ('category', 'rarity')
    search_fields = ('name',)


class ListingAdmin(admin.ModelAdmin):
    filter_horizontal = ('cards',)
    list_display = ('name', 'seller', 'price', 'condition', 'is_sold', 'created_at')
    list_filter = ('is_sold', 'condition', 'created_at')
    search_fields = ('name', 'seller__username')
    readonly_fields = ('created_at',)


class OrderAdmin(admin.ModelAdmin):
    list_display = ('listing', 'buyer', 'ordered_at')
    list_filter = ('ordered_at',)
    search_fields = ('listing__name', 'buyer__username')
    readonly_fields = ('ordered_at',)


class ReviewAdmin(admin.ModelAdmin):
    list_display = ('card', 'user', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('card__name', 'user__username')
    readonly_fields = ('created_at',)


class ComplaintAdmin(admin.ModelAdmin):
    list_display = ('subject', 'user', 'created_at', 'is_resolved')
    list_filter = ('is_resolved', 'created_at')
    search_fields = ('subject', 'user__username')
    readonly_fields = ('created_at',)


class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'event_date', 'location', 'entry_fee')
    list_filter = ('event_date',)
    search_fields = ('title', 'location')
    filter_horizontal = ('participants',)


# Register all models
dashboard_admin.register(Category, CategoryAdmin)
dashboard_admin.register(Card, CardAdmin)
dashboard_admin.register(Listing, ListingAdmin)
dashboard_admin.register(Order, OrderAdmin)
dashboard_admin.register(Review, ReviewAdmin)
dashboard_admin.register(Complaint, ComplaintAdmin)
dashboard_admin.register(Event, EventAdmin)
