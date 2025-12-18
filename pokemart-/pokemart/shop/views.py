
# shop/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Listing, Card, Category, Event, Order, WebsiteReview
from .decorators import admin_required 
from django.shortcuts import get_object_or_404
from .forms import ListingForm, CardForm
from django.utils import timezone
# Import our new decorator
from .forms import ListingForm # Make sure ListingForm is imported
from .models import Listing # Make sure Listing is imported
from django.contrib.auth.decorators import login_required
from .models import Listing, Order
from dashboard.forms import WebsiteReviewForm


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
    # Show the 5 most recent reviews (ordered by created_at)
    reviews = WebsiteReview.objects.all()[:5]
    return render(request, 'shop/about.html', {'reviews': reviews})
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
            form.save_m2m()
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
    listings = Listing.objects.filter(cards__category=category, is_sold=False).distinct()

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
        
        messages.success(request, f"You have successfully purchased {listing.name}!")
        
        # --- FIX #2: Redirect to the user's profile ---
        return redirect('profile', username=request.user.username)
    else:
        # If someone tries to access this URL directly (with GET), just redirect them
        return redirect('listing_detail', pk=pk)
    
# shop/views.py
from django.contrib.auth.models import User # Make sure User is imported
from .models import Listing, Category # Make sure Listing is imported
from .models import Listing, Category, Order # Make sure Order is imported

def profile_view(request, username):
    profile_user = get_object_or_404(User, username=username)
    listings = Listing.objects.filter(seller=profile_user, is_sold=False).order_by('-created_at')
    purchase_history = Order.objects.filter(buyer=profile_user).order_by('-ordered_at')

    # --- ADD THIS LINE ---
    applied_events = profile_user.attended_events.all().order_by('-event_date')

    context = {
        'profile_user': profile_user,
        'listings': listings,
        'purchase_history': purchase_history,
        'applied_events': applied_events, # Pass events to template
    }
    return render(request, 'shop/profile.html', context)

# shop/views.py
from .models import Event # Import Event
from django.utils import timezone # To show upcoming events

def event_list_view(request):
    # Get all events (upcoming and past) ordered by date
    events = Event.objects.all().order_by('-event_date')
    context = {
        'events': events
    }
    return render(request, 'shop/event_list.html', context)

def event_detail_view(request, pk):
    event = get_object_or_404(Event, pk=pk)

    # Check if the current user has already applied
    is_participant = False
    if request.user.is_authenticated:
        is_participant = event.participants.filter(pk=request.user.pk).exists()

    context = {
        'event': event,
        'is_participant': is_participant
    }
    return render(request, 'shop/event_detail.html', context)

# shop/views.py
from django.contrib.auth.decorators import login_required

@login_required # This decorator handles non-logged-in users
def event_apply_view(request, pk):
    event = get_object_or_404(Event, pk=pk)

    # Only allow POST requests for this action
    if request.method == 'POST':
        # Add the current user to the list of participants
        event.participants.add(request.user)
        messages.success(request, f"You have successfully applied for {event.title}!")

    # Redirect back to the event detail page
    return redirect('event_detail', pk=pk)


@login_required
def website_review_create_view(request):
    """Create a new website review."""
    if request.method == 'POST':
        form = WebsiteReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.save()
            messages.success(request, 'Thank you for your review! We appreciate your feedback.')
            return redirect('about')
    else:
        form = WebsiteReviewForm()
    
    return render(request, 'shop/website_review_form.html', {'form': form})

