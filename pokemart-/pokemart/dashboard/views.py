from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from shop.models import Card, Category, Listing, Order, Review, Complaint, Event, WebsiteReview
from django.contrib.auth.models import User
from .forms import CardForm, CategoryForm, ListingForm, EventForm, ComplaintForm, ReviewForm, WebsiteReviewForm, WebsiteReviewReplyForm


def staff_required(user):
    """Check if user is staff or superuser."""
    return user.is_staff or user.is_superuser


# ============ CARD VIEWS ============
@login_required
@user_passes_test(staff_required)
def card_list(request):
    """List all cards with search and pagination."""
    cards = Card.objects.all()
    search_query = request.GET.get('q', '')
    
    if search_query:
        cards = cards.filter(Q(name__icontains=search_query) | Q(rarity__icontains=search_query))
    
    paginator = Paginator(cards, 10)
    page = request.GET.get('page')
    cards = paginator.get_page(page)
    
    return render(request, 'dashboard/card/list.html', {'cards': cards, 'search_query': search_query})


@login_required
@user_passes_test(staff_required)
def card_add(request):
    """Add a new card."""
    if request.method == 'POST':
        form = CardForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Card added successfully!')
            return redirect('dashboard:card_list')
    else:
        form = CardForm()
    
    return render(request, 'dashboard/card/form.html', {'form': form, 'title': 'Add Card'})


@login_required
@user_passes_test(staff_required)
def card_edit(request, pk):
    """Edit an existing card."""
    card = get_object_or_404(Card, pk=pk)
    
    if request.method == 'POST':
        form = CardForm(request.POST, instance=card)
        if form.is_valid():
            form.save()
            messages.success(request, 'Card updated successfully!')
            return redirect('dashboard:card_list')
    else:
        form = CardForm(instance=card)
    
    return render(request, 'dashboard/card/form.html', {'form': form, 'title': 'Edit Card', 'object': card})


@login_required
@user_passes_test(staff_required)
def card_delete(request, pk):
    """Delete a card."""
    card = get_object_or_404(Card, pk=pk)
    
    if request.method == 'POST':
        card.delete()
        messages.success(request, 'Card deleted successfully!')
        return redirect('dashboard:card_list')
    
    return render(request, 'dashboard/confirm_delete.html', {'object': card, 'model_name': 'Card'})


# ============ CATEGORY VIEWS ============
@login_required
@user_passes_test(staff_required)
def category_list(request):
    """List all categories."""
    categories = Category.objects.all()
    search_query = request.GET.get('q', '')
    
    if search_query:
        categories = categories.filter(name__icontains=search_query)
    
    paginator = Paginator(categories, 10)
    page = request.GET.get('page')
    categories = paginator.get_page(page)
    
    return render(request, 'dashboard/category/list.html', {'categories': categories, 'search_query': search_query})


@login_required
@user_passes_test(staff_required)
def category_add(request):
    """Add a new category."""
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category added successfully!')
            return redirect('dashboard:category_list')
    else:
        form = CategoryForm()
    
    return render(request, 'dashboard/category/form.html', {'form': form, 'title': 'Add Category'})


@login_required
@user_passes_test(staff_required)
def category_edit(request, pk):
    """Edit an existing category."""
    category = get_object_or_404(Category, pk=pk)
    
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category updated successfully!')
            return redirect('dashboard:category_list')
    else:
        form = CategoryForm(instance=category)
    
    return render(request, 'dashboard/category/form.html', {'form': form, 'title': 'Edit Category', 'object': category})


@login_required
@user_passes_test(staff_required)
def category_delete(request, pk):
    """Delete a category."""
    category = get_object_or_404(Category, pk=pk)
    
    if request.method == 'POST':
        category.delete()
        messages.success(request, 'Category deleted successfully!')
        return redirect('dashboard:category_list')
    
    return render(request, 'dashboard/confirm_delete.html', {'object': category, 'model_name': 'Category'})


# ============ LISTING VIEWS ============
@login_required
@user_passes_test(staff_required)
def listing_list(request):
    """List all listings."""
    listings = Listing.objects.all()
    search_query = request.GET.get('q', '')
    filter_sold = request.GET.get('sold', '')
    
    if search_query:
        listings = listings.filter(Q(name__icontains=search_query) | Q(seller__username__icontains=search_query))
    
    if filter_sold:
        listings = listings.filter(is_sold=filter_sold == 'true')
    
    paginator = Paginator(listings, 10)
    page = request.GET.get('page')
    listings = paginator.get_page(page)
    
    return render(request, 'dashboard/listing/list.html', {'listings': listings, 'search_query': search_query})


@login_required
@user_passes_test(staff_required)
def listing_add(request):
    """Add a new listing."""
    if request.method == 'POST':
        form = ListingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Listing added successfully!')
            return redirect('dashboard:listing_list')
    else:
        form = ListingForm()
    
    return render(request, 'dashboard/listing/form.html', {'form': form, 'title': 'Add Listing'})


@login_required
@user_passes_test(staff_required)
def listing_edit(request, pk):
    """Edit an existing listing."""
    listing = get_object_or_404(Listing, pk=pk)
    
    if request.method == 'POST':
        form = ListingForm(request.POST, instance=listing)
        if form.is_valid():
            form.save()
            messages.success(request, 'Listing updated successfully!')
            return redirect('dashboard:listing_list')
    else:
        form = ListingForm(instance=listing)
    
    return render(request, 'dashboard/listing/form.html', {'form': form, 'title': 'Edit Listing', 'object': listing})


@login_required
@user_passes_test(staff_required)
def listing_delete(request, pk):
    """Delete a listing."""
    listing = get_object_or_404(Listing, pk=pk)
    
    if request.method == 'POST':
        listing.delete()
        messages.success(request, 'Listing deleted successfully!')
        return redirect('dashboard:listing_list')
    
    return render(request, 'dashboard/confirm_delete.html', {'object': listing, 'model_name': 'Listing'})


# ============ EVENT VIEWS ============
@login_required
@user_passes_test(staff_required)
def event_list(request):
    """List all events."""
    events = Event.objects.all()
    search_query = request.GET.get('q', '')
    
    if search_query:
        events = events.filter(Q(title__icontains=search_query) | Q(location__icontains=search_query))
    
    paginator = Paginator(events, 10)
    page = request.GET.get('page')
    events = paginator.get_page(page)
    
    return render(request, 'dashboard/event/list.html', {'events': events, 'search_query': search_query})


@login_required
@user_passes_test(staff_required)
def event_add(request):
    """Add a new event."""
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Event added successfully!')
            return redirect('dashboard:event_list')
    else:
        form = EventForm()
    
    return render(request, 'dashboard/event/form.html', {'form': form, 'title': 'Add Event'})


@login_required
@user_passes_test(staff_required)
def event_edit(request, pk):
    """Edit an existing event."""
    event = get_object_or_404(Event, pk=pk)
    
    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, 'Event updated successfully!')
            return redirect('dashboard:event_list')
    else:
        form = EventForm(instance=event)
    
    return render(request, 'dashboard/event/form.html', {'form': form, 'title': 'Edit Event', 'object': event})


@login_required
@user_passes_test(staff_required)
def event_delete(request, pk):
    """Delete an event."""
    event = get_object_or_404(Event, pk=pk)
    
    if request.method == 'POST':
        event.delete()
        messages.success(request, 'Event deleted successfully!')
        return redirect('dashboard:event_list')
    
    return render(request, 'dashboard/confirm_delete.html', {'object': event, 'model_name': 'Event'})


# ============ COMPLAINT VIEWS ============
@login_required
@user_passes_test(staff_required)
def complaint_list(request):
    """List all complaints."""
    complaints = Complaint.objects.all()
    search_query = request.GET.get('q', '')
    filter_resolved = request.GET.get('resolved', '')
    
    if search_query:
        complaints = complaints.filter(Q(subject__icontains=search_query) | Q(user__username__icontains=search_query))
    
    if filter_resolved:
        complaints = complaints.filter(is_resolved=filter_resolved == 'true')
    
    paginator = Paginator(complaints, 10)
    page = request.GET.get('page')
    complaints = paginator.get_page(page)
    
    return render(request, 'dashboard/complaint/list.html', {'complaints': complaints, 'search_query': search_query})


@login_required
@user_passes_test(staff_required)
def complaint_edit(request, pk):
    """Edit a complaint (mark as resolved)."""
    complaint = get_object_or_404(Complaint, pk=pk)
    
    if request.method == 'POST':
        complaint.is_resolved = request.POST.get('is_resolved') == 'on'
        complaint.save()
        messages.success(request, 'Complaint updated successfully!')
        return redirect('dashboard:complaint_list')
    
    return render(request, 'dashboard/complaint/edit.html', {'complaint': complaint})


@login_required
@user_passes_test(staff_required)
def complaint_delete(request, pk):
    """Delete a complaint."""
    complaint = get_object_or_404(Complaint, pk=pk)
    
    if request.method == 'POST':
        complaint.delete()
        messages.success(request, 'Complaint deleted successfully!')
        return redirect('dashboard:complaint_list')
    
    return render(request, 'dashboard/confirm_delete.html', {'object': complaint, 'model_name': 'Complaint'})


# ============ REVIEW VIEWS ============
@login_required
@user_passes_test(staff_required)
def review_list(request):
    """List all reviews."""
    reviews = Review.objects.all()
    search_query = request.GET.get('q', '')
    
    if search_query:
        reviews = reviews.filter(Q(card__name__icontains=search_query) | Q(user__username__icontains=search_query))
    
    paginator = Paginator(reviews, 10)
    page = request.GET.get('page')
    reviews = paginator.get_page(page)
    
    return render(request, 'dashboard/review/list.html', {'reviews': reviews, 'search_query': search_query})


@login_required
@user_passes_test(staff_required)
def review_delete(request, pk):
    """Delete a review."""
    review = get_object_or_404(Review, pk=pk)
    
    if request.method == 'POST':
        review.delete()
        messages.success(request, 'Review deleted successfully!')
        return redirect('dashboard:review_list')
    
    return render(request, 'dashboard/confirm_delete.html', {'object': review, 'model_name': 'Review'})


# ============ ORDER VIEWS ============
@login_required
@user_passes_test(staff_required)
def order_list(request):
    """List all orders."""
    orders = Order.objects.all()
    search_query = request.GET.get('q', '')
    
    if search_query:
        orders = orders.filter(Q(listing__name__icontains=search_query) | Q(buyer__username__icontains=search_query))
    
    paginator = Paginator(orders, 10)
    page = request.GET.get('page')
    orders = paginator.get_page(page)
    
    return render(request, 'dashboard/order/list.html', {'orders': orders, 'search_query': search_query})


@login_required
@user_passes_test(staff_required)
def order_delete(request, pk):
    """Delete an order."""
    order = get_object_or_404(Order, pk=pk)
    
    if request.method == 'POST':
        order.delete()
        messages.success(request, 'Order deleted successfully!')
        return redirect('dashboard:order_list')
    
    return render(request, 'dashboard/confirm_delete.html', {'object': order, 'model_name': 'Order'})


# ============ USER VIEWS ============
@login_required
@user_passes_test(staff_required)
def user_list(request):
    """List all users."""
    users = User.objects.all()
    search_query = request.GET.get('q', '')
    
    if search_query:
        users = users.filter(Q(username__icontains=search_query) | Q(email__icontains=search_query))
    
    paginator = Paginator(users, 10)
    page = request.GET.get('page')
    users = paginator.get_page(page)
    
    return render(request, 'dashboard/user/list.html', {'users': users, 'search_query': search_query})


# ============ WEBSITE REVIEW VIEWS ============
@login_required
@user_passes_test(staff_required)
def website_review_list(request):
    """List all website reviews."""
    reviews = WebsiteReview.objects.all()
    search_query = request.GET.get('q', '')
    
    if search_query:
        reviews = reviews.filter(Q(user__username__icontains=search_query) | Q(description__icontains=search_query))
    
    paginator = Paginator(reviews, 10)
    page = request.GET.get('page')
    reviews = paginator.get_page(page)
    
    return render(request, 'dashboard/website_review/list.html', {'reviews': reviews, 'search_query': search_query})


@login_required
@user_passes_test(staff_required)
def website_review_reply(request, pk):
    """Admin reply to a website review."""
    review = get_object_or_404(WebsiteReview, pk=pk)
    
    if request.method == 'POST':
        form = WebsiteReviewReplyForm(request.POST, instance=review)
        if form.is_valid():
            form.save()
            messages.success(request, 'Reply sent successfully!')
            return redirect('dashboard:website_review_list')
    else:
        form = WebsiteReviewReplyForm(instance=review)
    
    return render(request, 'dashboard/website_review/reply.html', {'form': form, 'review': review})


@login_required
@user_passes_test(staff_required)
def website_review_delete(request, pk):
    """Delete a website review."""
    review = get_object_or_404(WebsiteReview, pk=pk)
    
    if request.method == 'POST':
        review.delete()
        messages.success(request, 'Review deleted successfully!')
        return redirect('dashboard:website_review_list')
    
    return render(request, 'dashboard/confirm_delete.html', {'object': review, 'object_type': 'Website Review'})
