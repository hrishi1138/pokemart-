from django.db import models
# shop/models.py
from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify # Import this helper


# Model for a unique Pokémon Card
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, help_text="e.g., Fire-type, Sword & Shield, Legendary")
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    image = models.ImageField(upload_to='category_images/', blank=True, null=True, help_text="Upload an image for the category")
    # Automatically create a URL-friendly slug from the name
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"

class Card(models.Model):
    name = models.CharField(max_length=100)
    rarity = models.CharField(max_length=50)
    image_url = models.URLField(max_length=250, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='cards')

    def __str__(self):
        return f"{self.name} ({self.category.name if self.category else 'No Category'})"
    
    def __str__(self):
        return f"{self.name} ({self.rarity})"

# Model for a specific Card being sold by a User
class Listing(models.Model):
    CONDITION_CHOICES = [
        ('M', 'Mint'),
        ('NM', 'Near Mint'),
        ('LP', 'Lightly Played'),
        ('HP', 'Heavily Played'),
    ]
    name = models.CharField(max_length=200, help_text="e.g., 'Mint Charizard V' or 'Kanto Starter Pack'")
    
    # CHANGE THIS FIELD:
    # From: card = models.ForeignKey(Card, on_delete=models.CASCADE)
    # To:
    cards = models.ManyToManyField(Card, related_name="listings")
    seller = models.ForeignKey(User, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    condition = models.CharField(max_length=2, choices=CONDITION_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    is_sold = models.BooleanField(default=False)

    def __str__(self):
        return f"Listing: {self.name} by {self.seller.username}"
# Model to track a completed purchase
class Order(models.Model):
    listing = models.OneToOneField(Listing, on_delete=models.CASCADE)
    buyer = models.ForeignKey(User, on_delete=models.CASCADE)
    ordered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order for {self.listing.card.name} purchased by {self.buyer.username}"

# Model for User Reviews on Cards
class Review(models.Model):
    RATING_CHOICES = [(i, str(i)) for i in range(1, 6)] # Creates choices from 1 to 5
    card = models.ForeignKey(Card, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=RATING_CHOICES)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review for {self.card.name} by {self.user.username}"

# Model for Users to submit complaints
class Complaint(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_resolved = models.BooleanField(default=False)

    def __str__(self):
        return f"Complaint: '{self.subject}' by {self.user.username}"

# Create your models here.
# shop/models.py
from django.db import models
from django.contrib.auth.models import User
# ... other models

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    event_date = models.DateTimeField()
    location = models.CharField(max_length=200, default="Online")
    entry_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    # This links Users to Events.
    # A user can attend many events, and an event can have many participants.
    participants = models.ManyToManyField(User, related_name='attended_events', blank=True)

    def __str__(self):
        return self.title


# Model for Website Reviews
class WebsiteReview(models.Model):
    RATING_CHOICES = [(i, str(i)) for i in range(0, 6)]  # 0 to 5 stars
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='website_reviews')
    rating = models.IntegerField(choices=RATING_CHOICES)
    description = models.TextField(help_text="Share your experience with our website")
    admin_reply = models.TextField(blank=True, null=True, help_text="Admin response to the review")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Website Review by {self.user.username} - {self.rating} stars"
    
    class Meta:
        ordering = ['-created_at']