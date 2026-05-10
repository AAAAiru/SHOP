from django.db import models


class Goods(models.Model):
    name = models.CharField(max_length=100, verbose_name="商品名")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="价格")
    stock = models.IntegerField(default=0, verbose_name="库存")
    image = models.ImageField(upload_to="goods/", null=True, blank=True, verbose_name="图片")
    create_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "商品"
        verbose_name_plural = "商品"