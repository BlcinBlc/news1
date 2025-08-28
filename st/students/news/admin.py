from django.contrib import admin
from django.utils.safestring import mark_safe

from .models import Category, News, Comment


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    pass


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    can_delete = False
    readonly_fields = ('text', 'user')


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ("pk", "title", "views", "created", "updated", "category", "get_image", "published")
    list_display_links = ("pk", "title")
    list_filter = ("category", "published")
    list_editable = ("category", "published")
    search_fields = ("title", "description")
    # list_per_page = 2
    readonly_fields = ('views',)
    inlines = [
        CommentInline
    ]

    def get_image(self, obj: News):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" width="60px">')
        return '-'
