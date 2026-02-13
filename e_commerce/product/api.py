

from product.models import Product
from django.http import JsonResponse

def product_api(request):
    limit = int(request.GET.get('limit',1))
    offset = int(request.GET.get('offset',0))
    search = request.GET.get('search')

    products = Product.objects.all()

    if search:
        products = products.filter(name__icontains=search)
    

    start = offset
    end = offset + limit

    new_data = products[start:end]

    products = list(new_data.values("id","name","image","retail_price","discounted_price"))
    for prod in products:
        product_obj = Product.objects.get(id=prod["id"])
        prod['discount_percenteage'] = product_obj.discount_percenteage
        prod['image_url'] = product_obj.image.url
    return JsonResponse({
        'data':products,
    })

    


