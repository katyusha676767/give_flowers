import os
import django
from django.core.management.base import BaseCommand
from store.models import Bouquet  
from django.utils import timezone

class Command(BaseCommand):
    help = 'Создает 15 объектов Bouquet в базе данных'

    def handle(self, *args, **kwargs):
        bouquets_data = [
            {
                "title": "Букет 33 роз",
                "photo": "bouquets/roses.jpg",
                "price": 1149.00,
                "delivery": "Доставка до двери",
                "compound": "Розы, упаковка",
                "created_at": timezone.now(),
                "updated_at": timezone.now(),
                "is_popular": 0
            },
            
            {
                "title": "Букет 32 роз",
                "photo": "bouquets/svetochki.jpg",
                "price": 1000000.00,
                "delivery": "Доставка до двери",
                "compound": "Розы, упаковка",
                "created_at": timezone.now(),
                "updated_at": timezone.now(),
                "is_popular": 1
            },
            {
                "title": "кошка4",
                "photo": "bouquets/mix.jpg",
                "price": 1340009.00,
                "delivery": "Доставка до двери",
                "compound": "Розы, упаковка",
                "created_at": timezone.now(),
                "updated_at": timezone.now(),
                "is_popular": 1
            },
            {
                "title": "кошка2",
                "photo": "bouquets/mix.jpg",
                "price": 1349.00,
                "delivery": "Доставка до двери",
                "compound": "Розы, упаковка",
                "created_at": timezone.now(),
                "updated_at": timezone.now(),
                "is_popular": 0
            },
            {
                "title": "Букет 30 роз123",
                "photo": "bouquets/roses.jpg",
                "price": 1349.00,
                "delivery": "Доставка до двери",
                "compound": "Розы, упаковка",
                "created_at": timezone.now(),
                "updated_at": timezone.now(),
                "is_popular": 0
            },
            {
                "title": "Букет 30 роз",
                "photo": "bouquets/roses.jpg",
                "price": 1349.00,
                "delivery": "Доставка до двери",
                "compound": "Розы, упаковка",
                "created_at": timezone.now(),
                "updated_at": timezone.now(),
                "is_popular": 0
            },
            {
                "title": "Букет 30 роз",
                "photo": "bouquets/roses.jpg",
                "price": 1349.00,
                "delivery": "Доставка до двери",
                "compound": "Розы, упаковка",
                "created_at": timezone.now(),
                "updated_at": timezone.now(),
                "is_popular": 1
            },
            {
                "title": "Букет 30 роз",
                "photo": "bouquets/roses.jpg",
                "price": 1349.00,
                "delivery": "Доставка до двери",
                "compound": "Розы, упаковка",
                "created_at": timezone.now(),
                "updated_at": timezone.now(),
                "is_popular": 0
            },
           

        ]

        for data in bouquets_data:
            Bouquet.objects.create(**data)

        self.stdout.write(self.style.SUCCESS('Успешно создано 15 объектов Bouquet'))