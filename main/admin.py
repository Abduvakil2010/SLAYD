from django.contrib import admin
from .models import Portfolio
from django.utils.html import format_html


@admin.register(Portfolio)
class PortfolioAdmin(admin.ModelAdmin):
    list_display = ('nomi', 'tavsif', 'rasm_korinish', 'link')  # e'tibor: rasm_korinish

    def rasm_korinish(self, obj):
        if obj.rasm:
            return format_html('<img src="{}" width="50" />', obj.rasm.url)
        return "-"

    rasm_korinish.short_description = 'Rasm'
