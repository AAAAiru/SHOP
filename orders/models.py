
# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from goods.models import Goods

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    goods = models.ForeignKey(Goods, on_delete=models.CASCADE)
    num = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.user.username} - {self.goods.name}"

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    order_no = models.CharField(max_length=50, unique=True)
    create_time = models.DateTimeField(auto_now_add=True)
    status = models.IntegerField(default=0)  # 0未支付 1已支付

    def __str__(self):
        return self.order_no

class OrderGoods(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    goods = models.ForeignKey(Goods, on_delete=models.CASCADE)
    num = models.IntegerField()