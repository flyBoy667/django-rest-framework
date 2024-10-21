from rest_framework import routers

from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from shop.views import CategoryAPIView, ProductAPIView, CategoryViewSet, ProductViewSet, ArticleViewSet, \
    AdminCategoryViewSet, AdminArticleViewSet

router = routers.SimpleRouter()

router.register('category', CategoryViewSet, 'category')
router.register('product', ProductViewSet, 'product')
router.register('article', ArticleViewSet, 'article')
router.register('admin/category', AdminCategoryViewSet, 'admin-category')
router.register('admin/article', AdminArticleViewSet, 'admin-article')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),
    path('api/token/', TokenObtainPairView.as_view(), name='obtain_tokens'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='refresh_token'),
    # path('api/category', CategoryAPIView.as_view()),
    # path('api/product/', ProductAPIView.as_view()),
    path('api/', include(router.urls))
]
