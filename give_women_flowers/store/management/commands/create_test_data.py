from django.core.management.base import BaseCommand
from store.models import Bouquet, BouquetCategory

class Command(BaseCommand):
    help = 'Создает тестовые данные'

    def handle(self, *args, **kwargs):
        category = BouquetCategory.objects.create(name="Розы")
        Bouquet.objects.create(title="Букет 25 роз", price=1000.00, delivery="Доставка", compound="Розы, упаковка")
        self.stdout.write(self.style.SUCCESS('Тестовые данные созданы!'))
