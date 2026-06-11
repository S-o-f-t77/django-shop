from blog import views
from django.urls import path

app_name = 'blog'

urlpatterns = [
    path('', views.BlogListView.as_view(), name='blog-list'),
    path('blog/<int:pk>/', views.blog_detail, name='blog-detail'),
    path('<int:pk>/comment/', views.comment_like, name='comment-like'),
]