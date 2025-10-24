
# shop/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
# shop/views.py
from .models import Listing # Add Listing to imports
from .models import Card # Make sure Card is imported
from .decorators import admin_required 
from django.shortcuts import get_object_or_404 # Import this
from .forms import ListingForm, CardForm # Import CardForm
# Import our new decorator
from .forms import ListingForm # Make sure ListingForm is imported
from .models import Listing # Make sure Listing is imported
from django.contrib.auth.decorators import login_required
from .models import Listing, Order


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful!")
            return redirect('home') # 'home' is a URL name we'll create next
    else:
        form = UserCreationForm()
    return render(request, 'shop/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                messages.error(request,"Invalid username or password.")
    form = AuthenticationForm()
    return render(request, 'shop/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, "You have successfully logged out.")
    return redirect('home')

def home_view(request):
    listings = Listing.objects.filter(is_sold=False).order_by('-created_at')
    return render(request, 'shop/home.html', {'listings': listings})

def about_view(request):
    return render(request, 'shop/about.html')
# shop/views.py


@admin_required
def manage_cards_view(request):
    # 1. Fetch all card objects from the database
    cards = Card.objects.all().order_by('name')

    # 2. Create a context dictionary to send the data to the template
    context = {
        'cards': cards
    }

    # 3. Render the template, passing in the context
    return render(request, 'shop/manage_cards.html', context)
## Why This Works ⚙️
# Create your views here.
# shop/views.py

# View for ADDING a new card
@admin_required
def card_create_view(request):
    if request.method == 'POST':
        form = CardForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'New card has been added successfully!')
            return redirect('manage_cards')
    else:
        form = CardForm()
    return render(request, 'shop/card_form.html', {'form': form, 'title': 'Add a New Card'})

# View for EDITING an existing card
@admin_required
def card_update_view(request, pk):
    card = get_object_or_404(Card, pk=pk)
    if request.method == 'POST':
        form = CardForm(request.POST, instance=card)
        if form.is_valid():
            form.save()
            messages.success(request, f'Card "{card.name}" has been updated successfully!')
            return redirect('manage_cards')
    else:
        form = CardForm(instance=card)
    return render(request, 'shop/card_form.html', {'form': form, 'title': f'Edit "{card.name}"'})

# shop/views.py

@admin_required
def card_delete_view(request, pk):
    card = get_object_or_404(Card, pk=pk)
    if request.method == 'POST':
        card_name = card.name
        card.delete()
        messages.success(request, f'Card "{card_name}" has been deleted.')
        return redirect('manage_cards')
    return render(request, 'shop/card_delete_confirm.html', {'card': card})

@login_required
def sell_card_view(request):
    if request.method == 'POST':
        form = ListingForm(request.POST)
        if form.is_valid():
            listing = form.save(commit=False)
            listing.seller = request.user
            listing.save()
            messages.success(request, 'Your card has been listed for sale!')
            return redirect('home')
    else:
        form = ListingForm()
    # This line connects the view to your new template
    return render(request, 'shop/sell_card.html', {'form': form})

# shop/views.py
from django.shortcuts import get_object_or_404
from .models import Listing, Category # Make sure to import models

def view_category_view(request, category_slug):
    # Find the category by its unique slug, or show a 404 page if not found
    category = get_object_or_404(Category, slug=category_slug)

    # Get all active listings where the card belongs to this category
    listings = Listing.objects.filter(card__category=category, is_sold=False)

    context = {
        'category': category,
        'listings': listings
    }
    return render(request, 'shop/view_category.html', context)

# shop/views.py
def home_view(request):
    listings = Listing.objects.filter(is_sold=False).order_by('-created_at')
    categories = Category.objects.all().order_by('name') # Get all categories

    context = {
        'listings': listings,
        'categories': categories, # Add categories to the context
    }
    return render(request, 'shop/home.html', context)

from django.contrib.auth.decorators import user_passes_test
from .forms import CategoryForm # Make sure CategoryForm is imported

@user_passes_test(lambda u: u.is_staff) # Restricts access to staff users
def create_category_view(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'New category created successfully!')
            return redirect('home')
    else:
        form = CategoryForm()
    return render(request, 'shop/create_category.html', {'form': form})

def listing_detail_view(request, pk):
    # Fetch the specific listing by its pk, or show a 404 page if not found
    listing = get_object_or_404(Listing, pk=pk)
    context = {
        'listing': listing
    }
    return render(request, 'shop/listing_detail.html', context)

@login_required # This decorator handles the login redirect
def buy_listing_view(request, pk):
    # This view should only accept POST requests for safety
    if request.method == 'POST':
        listing = get_object_or_404(Listing, pk=pk)

        # 1. Check if user is the seller
        if listing.seller == request.user:
            messages.error(request, "You cannot buy your own card.")
            return redirect('listing_detail', pk=pk)

        # 2. Check if card is already sold
        if listing.is_sold:
            messages.error(request, "This card has already been sold.")
            return redirect('listing_detail', pk=pk)

        # 3. Process the purchase
        listing.is_sold = True
        listing.save()
        Order.objects.create(listing=listing, buyer=request.user) # Create an order record
        
        messages.success(request, f"You have successfully purchased {listing.card.name}!")
        return redirect('home') # Redirect to homepage after purchase
    else:
        # If someone tries to access this URL directly (with GET), just redirect them
        return redirect('listing_detail', pk=pk)