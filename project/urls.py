from rest_framework import routers

from django.contrib import admin
from django.urls import path, include

from shop.views import CategoryAPIView, ProductAPIView, CategoryViewSet, ProductViewSet, ArticleViewSet

router = routers.SimpleRouter()

router.register('category', CategoryViewSet, 'category')
router.register('product', ProductViewSet, 'product')
router.register('article', ArticleViewSet, 'article')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),
    # path('api/category', CategoryAPIView.as_view()),
    # path('api/product/', ProductAPIView.as_view()),
    path('api/', include(router.urls))
]
