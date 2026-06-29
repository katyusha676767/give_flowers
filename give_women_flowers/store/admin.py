from django.contrib import admin
from .models import *

admin.site.register(Bouquet)
admin.site.register(Order)
admin.site.register(BouquetCategory)
admin.site.register(BouquetCategoryRelation)
admin.site.register(Review)
admin.site.register(DeliveryDetail)
