from django.contrib import admin
from blog.models import Post,Comment
# Register your models here.

# class prefix=register(className), Suffix=Admin
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ["title", "thumbnail"]

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    pass