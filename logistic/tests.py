from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from logistic.models import Product, Stock, StockProduct


class ProductAPITestCase(APITestCase):
    """Тесты для API продуктов"""

    def setUp(self):
        """Создание тестовых данных"""
        self.product1 = Product.objects.create(
            title="Помидоры",
            description="Свежие красные томаты"
        )
        self.product2 = Product.objects.create(
            title="Огурцы",
            description="Свежие зеленые огурцы"
        )

    def test_get_products_list(self):
        """Тест получения списка продуктов"""
        response = self.client.get('/api/v1/products/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)

    def test_create_product(self):
        """Тест создания продукта"""
        data = {
            "title": "Картофель",
            "description": "Молодой картофель"
        }
        response = self.client.post('/api/v1/products/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.count(), 3)

    def test_get_product_detail(self):
        """Тест получения детальной информации о продукте"""
        response = self.client.get(f'/api/v1/products/{self.product1.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], "Помидоры")

    def test_update_product(self):
        """Тест обновления продукта"""
        data = {
            "title": "Помидоры черри",
            "description": "Маленькие сладкие томаты"
        }
        response = self.client.put(
            f'/api/v1/products/{self.product1.id}/',
            data,
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.product1.refresh_from_db()
        self.assertEqual(self.product1.title, "Помидоры черри")

    def test_delete_product(self):
        """Тест удаления продукта"""
        response = self.client.delete(f'/api/v1/products/{self.product1.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Product.objects.count(), 1)

    def test_search_products(self):
        """Тест поиска продуктов"""
        response = self.client.get('/api/v1/products/?search=помид')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)


class StockAPITestCase(APITestCase):
    """Тесты для API складов"""

    def setUp(self):
        """Создание тестовых данных"""
        self.product1 = Product.objects.create(
            title="Помидоры",
            description="Свежие красные томаты"
        )
        self.product2 = Product.objects.create(
            title="Огурцы",
            description="Свежие зеленые огурцы"
        )
        self.stock = Stock.objects.create(address="г. Москва, ул. Ленина, 10")
        StockProduct.objects.create(
            stock=self.stock,
            product=self.product1,
            quantity=100,
            price=50.00
        )

    def test_get_stocks_list(self):
        """Тест получения списка складов"""
        response = self.client.get('/api/v1/stocks/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_create_stock(self):
        """Тест создания склада с позициями"""
        data = {
            "address": "г. Санкт-Петербург, Невский проспект, 25",
            "positions": [
                {
                    "product": self.product1.id,
                    "quantity": 200,
                    "price": "45.00"
                },
                {
                    "product": self.product2.id,
                    "quantity": 150,
                    "price": "30.00"
                }
            ]
        }
        response = self.client.post('/api/v1/stocks/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Stock.objects.count(), 2)

    def test_update_stock_positions(self):
        """Тест обновления позиций на складе"""
        data = {
            "positions": [
                {
                    "product": self.product1.id,
                    "quantity": 150,
                    "price": "55.00"
                }
            ]
        }
        response = self.client.patch(
            f'/api/v1/stocks/{self.stock.id}/',
            data,
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        position = StockProduct.objects.get(stock=self.stock, product=self.product1)
        self.assertEqual(position.quantity, 150)

    def test_filter_stocks_by_product(self):
        """Тест фильтрации складов по продукту"""
        response = self.client.get(f'/api/v1/stocks/?products={self.product1.id}')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_search_stocks_by_product_name(self):
        """Тест поиска складов по названию продукта"""
        response = self.client.get('/api/v1/stocks/?search=помид')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)