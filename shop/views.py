from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet
from shop.models import Category, Product, Article
from shop.permissions import IsAdminAuthenticated
from shop.serializers import CategoryDetailSerializer, ProductDetailSerializer, ProductListSerializer, \
    ArticleListSerializer, \
    CategoryListSerializer, ArticleDetailSerializer


class MultipleSerializerMixin:
    detail_serializer_class = None

    def get_serializer_class(self):
        if self.action == 'retrieve' and self.detail_serializer_class is not None:
            return self.detail_serializer_class
        return super().get_serializer_class()


class AdminArticleViewSet(MultipleSerializerMixin, ModelViewSet):
    serializer_class = ArticleListSerializer
    detail_serializer_class = ArticleDetailSerializer

    def get_queryset(self):
        return Article.objects.all()


class AdminCategoryViewSet(MultipleSerializerMixin, ModelViewSet):
    detail_serializer_class = CategoryDetailSerializer
    serializer_class = CategoryListSerializer
    # Nous avons simplement à appliquer la permission sur le viewset
    # permission_classes = [IsAuthenticated]
    # Persmission perso:
    permission_classes = [IsAdminAuthenticated]

    def get_queryset(self):
        return Category.objects.all()


class CategoryViewSet(MultipleSerializerMixin, ReadOnlyModelViewSet):
    serializer_class = CategoryListSerializer
    detail_serializer_class = CategoryDetailSerializer

    @action(detail=True, methods=['post'])
    def disable(self, request, pk):
        self.get_object().disable()
        return Response()

    def get_queryset(self):
        return Category.objects.filter(active=True)


class ArticleViewSet(ReadOnlyModelViewSet):
    serializer_class = ArticleListSerializer

    def get_queryset(self):
        queryset = Article.objects.filter(active=True)
        product_id = self.request.GET.get('product_id')

        if product_id:
            queryset = queryset.filter(product_id=product_id)
        return queryset


class ProductViewSet(MultipleSerializerMixin, ReadOnlyModelViewSet):
    serializer_class = ProductListSerializer
    detail_serializer_class = ProductDetailSerializer

    @action(detail=True, methods=['post'])
    def disable(self, request, pk):
        self.get_object().disable()
        return Response()

    def get_queryset(self):
        category_id = self.request.GET.get('category_id')
        all_products = self.request.GET.get('all')
        queryset = Product.objects.filter(active=True)

        if all_products:
            queryset = Product.objects.all()

        if category_id:
            queryset = queryset.filter(category_id=category_id)
        return queryset


class CategoryAPIView(APIView):

    def get(self, *args, **kwargs):
        categories = Category.objects.all()
        serializer = CategoryDetailSerializer(categories, many=True)
        return Response(serializer.data)


class ProductAPIView(APIView):

    def get(self, *args, **kwargs):
        products = Product.objects.all()
        serializer = ProductDetailSerializer(products, many=True)
        return Response(serializer.data)
