from django.test import TestCase
from django.urls import reverse
from .models import Category, Product

class CategoryModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name='Тестовая категория',
            slug='test-category',
            description='Описание тестовой категории'
        )

    def test_category_creation(self):
        self.assertEqual(str(self.category), 'Тестовая категория')
        self.assertEqual(self.category.slug, 'test-category')

class ProductModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name='Тестовая категория',
            slug='test-category'
        )
        self.product = Product.objects.create(
            category=self.category,
            name='Тестовый товар',
            slug='test-product',
            description='Описание тестового товара',
            price=100.00,
            is_available=True
        )

    def test_product_creation(self):
        self.assertEqual(str(self.product), 'Тестовый товар')
        self.assertEqual(self.product.price, 100.00)
        self.assertTrue(self.product.is_available)

class HomePageTest(TestCase):
    def test_home_page_status_code(self):
        response = self.client.get(reverse('main:home'))
        self.assertEqual(response.status_code, 200)

class CategoryPageTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name='Тестовая категория',
            slug='test-category'
        )

    def test_category_page_status_code(self):
        response = self.client.get(reverse('main:category', kwargs={'slug': 'test-category'}))
        self.assertEqual(response.status_code, 200)