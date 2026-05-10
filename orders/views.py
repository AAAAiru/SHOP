from django.shortcuts import render, redirect
from goods.models import Goods
from .models import Cart, Order
from django.contrib.auth.decorators import login_required
from alipay import AliPay
import uuid

# 加入购物车
@login_required
def add_cart(request, id):
    goods = Goods.objects.get(id=id)
    cart = Cart.objects.filter(user=request.user, goods=goods).first()
    
    if cart:
        cart.num += 1
        cart.save()
    else:
        Cart.objects.create(user=request.user, goods=goods, num=1)
    return redirect('/cart/')

# 购物车列表
@login_required
def cart_list(request):
    carts = Cart.objects.filter(user=request.user)
    return render(request, 'cart.html', {"carts": carts})

# 支付宝沙箱支付
@login_required
def pay(request):
    # 生成唯一订单号
    order_no = str(uuid.uuid4())
    
    # 创建订单
    Order.objects.create(
        user=request.user,
        order_no=order_no,
        status=0  # 未支付
    )

    # 支付宝沙箱初始化（这里用的是示例密钥，实际运行需替换为你自己的）
    alipay = AliPay(
        appid="9021000000000000",
        app_notify_url=None,
        app_private_key_string="""-----BEGIN RSA PRIVATE KEY-----
MIIEpAIBAAKCAQEAz+xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
-----END RSA PRIVATE KEY-----""",
        alipay_public_key_string="""-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
-----END PUBLIC KEY-----""",
        sign_type="RSA2",
        debug=True
    )

    # 构造支付请求
    url = alipay.api_alipay_trade_page_pay(
        subject="Django商城订单",
        out_trade_no=order_no,
        total_amount="0.01",
        return_url="http://127.0.0.1:8000/"
    )

    pay_url = "https://openapi-sandbox.dl.alipaydev.com/gateway.do?" + url
    return redirect(pay_url)