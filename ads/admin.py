from django.contrib import admin
from .models import Category, Ad, Favorite

admin.site.register(Category)
admin.site.register(Ad)
admin.site.register(Favorite)
