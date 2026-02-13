from django.shortcuts import render
from django.http import HttpResponse
from django.views import View

from product.models import Product
from django.contrib.auth.decorators import login_required

# Create your views here.
# @login_required
def product_page(request):
    Context = {}
    product_obj = Product.objects.filter()
    Context["products"] = product_obj
    Product.objects.create()
    print(Context)
    return render(request,'pages/product.html',Context)


# 400  > data

# per_page > 10 -> limit

# first_page > 0 - 10 -> 0 offset
# second_page > 10 - 20 > 11 offset

# offset - 0 initial state
# limit - 10

# offset = 10 - 0 + 10 1st state
# limit = 10


# offset = 21 - 11 + 10 2nd state
# limit = 10

# offset = offset + limit - > next

# offset = offset - limit - > previous


# 400 > data

# per page > 10

# limit = 10

# first page_num = 1
# offset = 0

# second page number = 2
# offset=11

# third page number = 3
# offset = 21

# offset = limit 

# (1 - 1) * 10 = 0

# (2 - 1) * 10 = 10

# (3 -1 ) * 10 = 20


