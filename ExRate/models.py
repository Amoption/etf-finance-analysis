from django.db import models

class YuanExchange(models.Model):
    date = models.DateField(unique=True, verbose_name="日期")
    usd = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="美元")
    eur = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="欧元")
    jpy = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="日元")
    hkd = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="港元")
    gbp = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="英镑")
    aud = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="澳元")
    nzd = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="新西兰元")
    sgd = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="新加坡元")
    chf = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="瑞士法郎")
    cad = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="加元")
    myr = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="林吉特")
    rub = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="卢布")
    zar = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="兰特")
    krw = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="韩元")
    aed = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="迪拉姆")
    sar = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="里亚尔")
    huf = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="福林")
    pln = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="兹罗提")
    dkk = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="丹麦克朗")
    sek = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="瑞典克朗")
    nok = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="挪威克朗")
    lila = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="里拉")
    mxn = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="比索")
    thb = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="泰铢")
    mop = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True, verbose_name="澳门元")

    def __str__(self):
        return f"汇率数据 - {self.date}"

    class Meta:
        verbose_name = "人民币汇率"
        verbose_name_plural = "人民币汇率数据"
        ordering = ["date"]


class Currency_name(models.Model):
    code = models.CharField(max_length=10, unique=True, verbose_name="货币代码")
    name = models.CharField(max_length=50, verbose_name="货币名称")

    def __str__(self):
        return f"{self.code} - {self.name}"

    class Meta:
        verbose_name = "货币名称"
        verbose_name_plural = "货币名称列表"
        ordering = ["code"]