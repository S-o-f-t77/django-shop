from django.contrib import admin
from modeltranslation.admin import TranslationAdmin

from products.models import CategoryModel, BrandModel, SizeModel, ColorModel, ProductModel

class MyTranslationAdmin(TranslationAdmin):
    class Media:
        js = (
            'https//ajax.googlespis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'https//ajax_googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.css'
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_transition_fields.css',)
        }

@admin.register(CategoryModel)
class CategoryModelAdmin(MyTranslationAdmin):
    list_display = ['name',]
    search_fields = ['name',]
    list_filter = ['name',]

admin.site.register(BrandModel)
admin.site.register(SizeModel)

@admin.register(ColorModel)
class ColorModelAdmin(MyTranslationAdmin):
    list_display = ['name',]
    search_fields = ['name',]
    list_filter = ['name',]

@admin.register(ProductModel)
class ProductAdmin(MyTranslationAdmin):
    list_display = ['name', 'category', 'brand', 'get_price']
    search_fields = ['name', 'category', 'brand']
    list_filter = ['name', 'category', 'brand', 'colors']