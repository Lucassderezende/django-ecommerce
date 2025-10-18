from django.contrib import admin
from .models import Products,Order

admin.site.site_header = "Shop"
admin.site.site_title = "Virtual store"
admin.site.index_title = "Manage store"

class ProductAdmin(admin.ModelAdmin):

    def change_category_to_default(self, request, queryset):
        queryset.update(category="Default")

    change_category_to_default.short_description = "Default category"
    list_display = ("title","price","discount_price","category","description")
    search_fields = ("title",)
    actions = ("change_category_to_default",)
    list_editable = ("price","category",)

admin.site.register(Products,ProductAdmin)
admin.site.register(Order)