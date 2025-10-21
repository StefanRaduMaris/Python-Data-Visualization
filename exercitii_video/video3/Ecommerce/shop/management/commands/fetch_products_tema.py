from django.core.management.base import BaseCommand, CommandError
from shop.models import Product
from django.core.files.base import ContentFile
import requests
from shop.models import Product, Category
import time
import random

### python manage.py fetch_categories
class Command(BaseCommand):
    help = "Fetch categories from https://dummyjson.com/products/categories"

    def handle(self, *args, **options):
        BASE_URL = "https://dummyjson.com/"
        URL_PRODUCTS = BASE_URL + "products"
        limit=50
        response = requests.get(URL_PRODUCTS,params={'limit':limit})
        products_list = response.json()['products']
        for prod_dict in products_list:
            name=prod_dict['title']
            slug=str(name).lower().replace(" ",'-')
            description=prod_dict['description']
            price=prod_dict['price']

            if Product.objects.filter(name=name,description=description,slug=slug):
                print('Produsul exista')
                continue
                
            image_url = prod_dict["thumbnail"]
            image_response = requests.get(image_url)

            image_content = image_response.content
            product = Product(name=name, slug=slug, description=description, price=price)
            category_name=prod_dict['category']
            category_object=Category.objects.filter(name=category_name).first()
            if category_object:
                product.category=category_object
                print('A gasit categoria')
            product.image.save(name, ContentFile(image_content))

            product.save()
            time.sleep(random.randint(2,5))
         

        
        print("S-a terminat...")
