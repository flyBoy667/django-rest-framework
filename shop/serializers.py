from rest_framework.serializers import ModelSerializer
from shop.models import Category, Product


class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        exclude = ['active', ]


class ProductSerializer(ModelSerializer):
    class Meta:
        model = Product
        exclude = ['active', 'description', 'date_updated']
        # fields = '__all__'
