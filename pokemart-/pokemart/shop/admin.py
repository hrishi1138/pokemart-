from django.contrib import admin
# shop/admin.py
from django.contrib import admin
from .models import Card, Listing, Order, Review, Complaint, Category, WebsiteReview # Add Category

class ListingAdmin(admin.ModelAdmin):
    filter_horizontal = ('cards',)
    list_display = ('name', 'seller', 'price', 'condition', 'is_sold', 'created_at')
    list_filter = ('is_sold', 'condition')
    search_fields = ('card__name', 'seller__username')

class OrderAdmin(admin.ModelAdmin):
    list_display = ('listing', 'buyer', 'ordered_at')
    search_fields = ('listing__card__name', 'buyer__username')

class ComplaintAdmin(admin.ModelAdmin):
    list_display = ('subject', 'user', 'created_at', 'is_resolved')
    list_filter = ('is_resolved',)

# admin.site.register(Card)
admin.site.register(Listing, ListingAdmin)
admin.site.register(Order, OrderAdmin)
admin.site.register(Review)
admin.site.register(Complaint, ComplaintAdmin)
admin.site.register(WebsiteReview)
# admin.site.register(Category)
# shop/admin.py
# from .models import Category



# Register your models here.
# shop/admin.py
# from django.contrib import admin
# from .models import Card, Listing, Order, Review, Complaint, Category # Add Category

# ... other admin classes ...

# shop/admin.py

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    # ADD 'image' TO THE LIST DISPLAY
    list_display = ('name', 'slug', 'image') 
    prepopulated_fields = {'slug': ('name',)}
    
@admin.register(Card)
class CardAdmin(admin.ModelAdmin):
    list_display = ('name', 'rarity', 'category') # Add category to the list view
    list_filter = ('category', 'rarity')
    search_fields = ('name',)
# shop/admin.py
from .models import Event # Add Event

admin.site.register(Event) # Register the new model