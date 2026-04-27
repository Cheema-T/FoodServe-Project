from django.db import models
from django.utils.text import slugify

class FoodCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Food Categories"
        ordering = ['name']
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name

class FoodItem(models.Model):
    SPICE_LEVELS = [
        ('MILD', 'Mild'),
        ('MEDIUM', 'Medium'),
        ('HOT', 'Hot'),
        ('EXTRA_HOT', 'Extra Hot'),
    ]
    
    DIETARY_CHOICES = [
        ('VEG', 'Vegetarian'),
        ('VEGAN', 'Vegan'),
        ('GF', 'Gluten-Free'),
        ('NONE', 'None'),
    ]
    
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    category = models.ForeignKey(FoodCategory, on_delete=models.CASCADE, related_name='food_items')
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to='food_images/', default='food_images/default_food.jpg')
    is_available = models.BooleanField(default=True)
    spice_level = models.CharField(max_length=10, choices=SPICE_LEVELS, default='MILD')
    dietary_info = models.CharField(max_length=10, choices=DIETARY_CHOICES, default='NONE')
    preparation_time = models.IntegerField(help_text="Preparation time in minutes")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['category', 'name']
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.name} - €{self.price}"