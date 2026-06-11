from modeltranslation.translator import TranslationOptions, register

from products.models import CategoryModel, ProductModel, ColorModel


@register(CategoryModel)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('name',)

@register(ColorModel)
class ColorTranslationOptions(TranslationOptions):
    fields = ('name',)

@register(ProductModel)
class ProductTranslationOptions(TranslationOptions):
    fields = ('name', 'long_description', 'short_description')