from django.contrib import admin

# Register your models here.
from .models import Category, Product

class CategoryAdmin(admin.ModelAdmin):

   list_display = ('id', 'name', 'description')

   search_fields = ('name',)

 

class ProductAdmin(admin.ModelAdmin):

   list_display = ('id', 'name', 'category', 'price', 'stock', 'created_at')

   search_fields = ('name',)

   list_filter = ('category', 'created_at')


admin.site.register(Category, CategoryAdmin)

admin.site.register(Product, ProductAdmin)