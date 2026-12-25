from django.contrib import admin

from .models import Expense, Categorys

# Register your models here.

@admin.register(Categorys)
class CategoricsAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields= ('name',)
    ordering = ('name',)

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('id', 'user__username','user__email','category__name','description','amount','date')
    list_filter = ('category__name','date')
    search_fields = ('user__username','category__name',)
    ordering = ('-date',)
