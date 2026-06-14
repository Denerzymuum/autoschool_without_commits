from django.contrib import admin
from .models import Application
# Register your models here.




class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'phone_number', 'alternative_contact', 'submission_date')
    # list_display_links = ('id', 'name')
    # search_fields = ('name', 'age', 'experience')
    # list_editable = ('smokes',)
    # list_filter = ('rating', 'smokes')



admin.site.register(Application, ApplicationAdmin)