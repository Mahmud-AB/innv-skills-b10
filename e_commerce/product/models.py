import os
from django.db import models
from django_resized import ResizedImageField
# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=255,null=True,blank=True)
    def __str__(self):
        return self.name

class Color(models.Model):
    name = models.CharField(max_length=255,null=True,blank=True)

    def __str__(self):
        return self.name

def upload_image_path(instance,filename):
    extenstion = filename.split(".")[1]
    filename = f"{instance.name}.{extenstion}"
    return os.path.join('products/',filename)

class Product(models.Model):
    name = models.CharField(max_length=25,null=True,blank=True)
    product_code = models.CharField(max_length=255,null=True,blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE,null=True,blank=True)
    color = models.ManyToManyField(Color,blank=True)
    image = ResizedImageField(size=[500,300],quality=75, upload_to='products/',null=True,blank=True)
    # image = ResizedImageField(size=[500,300],quality=75, upload_to=upload_image_path,null=True,blank=True)
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2,default=0.0)#100.00
    retail_price = models.DecimalField(max_digits=10, decimal_places=2,default=0.0)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    
    @property
    def discount_percenteage(self):
        if self.discounted_price > 0:
            diff = self.retail_price - self.discounted_price
            percent = (diff/self.retail_price) * 100
            return round(percent,2)
        return 0
    
    def save(self, *arg, **kwargs):
        if self.image:
            name = self.image.name
            extension = name.split(".")[1]
            new_name = f"{self.name}_{self.product_code}.{extension}"
            print(name)
            print(extension)
            print(new_name)
            self.image.name = new_name
        super().save(*arg, **kwargs)
    
class Inventory(models.Model):
    product = models.OneToOneField(Product,null=True,blank=True,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.product.name} - {self.quantity}"    


# C - create - create,get_or_create
# r - read - get,filter,all
# u - update - update,get_or_update
# d - delete - delete
