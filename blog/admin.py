from django.contrib import admin

from blog.models import BannerModel, PostModel, CommentLikeModel
from blog.models import CommentModel

admin.site.register(BannerModel)
admin.site.register(PostModel)
admin.site.register(CommentModel)
admin.site.register(CommentLikeModel)