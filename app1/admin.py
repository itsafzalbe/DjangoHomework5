from django.contrib import admin
from .models import *
# Register your models here.

class NewsAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_ed', 'updated_ed', 'is_bool')
    list_display_links = ['title', 'created_ed', 'id']
    search_fields = ['title']
    list_editable = ['is_bool']

admin.site.register(News, NewsAdmin)
admin.site.register([Category])