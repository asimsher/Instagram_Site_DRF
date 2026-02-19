from django.contrib import admin
from .models import *

class PostContentInline(admin.TabularInline):
    model = PostContent
    extra = 1

class PostLikeInline(admin.TabularInline):
    model = PostLike
    extra = 1

class HashTagInline(admin.TabularInline):
    model = Post.hashtag.through
    extra = 1

class ReviewInline( admin.TabularInline ):
        model = Review
        extra = 1

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    inlines = [HashTagInline, PostLikeInline, PostContentInline, ReviewInline]
    exclude = ['hashtag']  # Моделдеги талаанын аты так жазылышы керек
    list_display = ('author', 'description', 'created_date')
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

class ReviewLikeInline( admin.TabularInline ):
    model = ReviewLike
    extra = 1

@admin.register(Review)
class PostAdmin(admin.ModelAdmin):
    inlines = [ReviewLikeInline]
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

class ArchiveItemInline( admin.TabularInline ):
    model = ArchiveItems
    extra = 1

@admin.register(Archive)
class PostAdmin(admin.ModelAdmin):
    inlines = [ArchiveItemInline]
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }
admin.site.register(UserProfile)
admin.site.register(Following)
admin.site.register(Nots)
admin.site.register(Stories)

