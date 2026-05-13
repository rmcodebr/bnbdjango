from django.contrib import admin
from .models import User

# Register your models here.


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
  list_display = ("name", "email", "is_staff", "is_active")
  list_filter = ("is_staff", "is_active")
  list_display_links = ('name', 'email')
  search_fields = ("name", "email")
