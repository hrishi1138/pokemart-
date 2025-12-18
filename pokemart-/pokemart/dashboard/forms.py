from django import forms
from shop.models import Card, Category, Listing, Event, Complaint, Review, WebsiteReview


class CardForm(forms.ModelForm):
    class Meta:
        model = Card
        fields = ['name', 'rarity', 'image_url', 'category']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Card name'}),
            'rarity': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Rare, Uncommon'}),
            'image_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'Image URL'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
        }


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'image']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Category name'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }


class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = ['name', 'cards', 'seller', 'price', 'condition', 'is_sold']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Listing name'}),
            'cards': forms.SelectMultiple(attrs={'class': 'form-control'}),
            'seller': forms.Select(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Price'}),
            'condition': forms.Select(attrs={'class': 'form-control'}),
            'is_sold': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description', 'event_date', 'location', 'entry_fee', 'participants']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Event title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Event description'}),
            'event_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Event location'}),
            'entry_fee': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Entry fee'}),
            'participants': forms.SelectMultiple(attrs={'class': 'form-control'}),
        }


class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ['subject', 'message', 'is_resolved']
        widgets = {
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Complaint subject'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Complaint message'}),
            'is_resolved': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['card', 'user', 'rating', 'comment']
        widgets = {
            'card': forms.Select(attrs={'class': 'form-control'}),
            'user': forms.Select(attrs={'class': 'form-control'}),
            'rating': forms.Select(attrs={'class': 'form-control'}),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Review comment'}),
        }


class WebsiteReviewForm(forms.ModelForm):
    class Meta:
        model = WebsiteReview
        fields = ['rating', 'description']
        widgets = {
            'rating': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Share your experience with our website...', 'rows': 5}),
        }


class WebsiteReviewReplyForm(forms.ModelForm):
    class Meta:
        model = WebsiteReview
        fields = ['admin_reply']
        widgets = {
            'admin_reply': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Admin reply...', 'rows': 4}),
        }
