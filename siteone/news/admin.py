from django.contrib import admin
from .models import Articles
# Register your models here.



class ArticlesAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'date',)
    list_display_links = ('id', 'title', )
    search_fields = ('id', 'title',)
    prepopulated_fields = {'slug': ('title',)}


admin.site.register(Articles, ArticlesAdmin)