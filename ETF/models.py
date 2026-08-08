
from django.db import models

class ETF2012_2016(models.Model):
    date = models.DateField(verbose_name="日期")
    open_price = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="开盘价")
    close_price = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="收盘价")
    high_price = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="最高价")
    low_price = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="最低价")
    volume = models.IntegerField(verbose_name="成交量")
    turnover = models.IntegerField(verbose_name="成交额")
    amplitude = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="振幅")
    change_percentage = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="涨跌幅")
    change_amount = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="涨跌额")
    turnover_rate = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="换手率")
    symbol = models.CharField(max_length=10, verbose_name="ETF Symbol")

    def __str__(self):
        return f"{self.symbol} - {self.date}"

    class Meta:
        verbose_name = "ETF 数据 2012_2016"
        verbose_name_plural = "ETF 数据 2012_2016"
        ordering = ['-date']

class ETF2017_2021(models.Model):
    date = models.DateField(verbose_name="日期")
    open_price = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="开盘价")
    close_price = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="收盘价")
    high_price = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="最高价")
    low_price = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="最低价")
    volume = models.IntegerField(verbose_name="成交量")
    turnover = models.IntegerField(verbose_name="成交额")
    amplitude = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="振幅")
    change_percentage = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="涨跌幅")
    change_amount = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="涨跌额")
    turnover_rate = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="换手率")
    symbol = models.CharField(max_length=10, verbose_name="ETF Symbol")

    def __str__(self):
        return f"{self.symbol} - {self.date}"

    class Meta:
        verbose_name = "ETF 数据 ETF2017_2021"
        verbose_name_plural = "ETF 数据 ETF2017_2021"
        ordering = ['-date']

class ETF2022_2026(models.Model):
    date = models.DateField(verbose_name="日期")
    open_price = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="开盘价")
    close_price = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="收盘价")
    high_price = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="最高价")
    low_price = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="最低价")
    volume = models.IntegerField(verbose_name="成交量")
    turnover = models.IntegerField(verbose_name="成交额")
    amplitude = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="振幅")
    change_percentage = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="涨跌幅")
    change_amount = models.DecimalField(max_digits=10, decimal_places=3, verbose_name="涨跌额")
    turnover_rate = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="换手率")
    symbol = models.CharField(max_length=10, verbose_name="ETF Symbol")

    def __str__(self):
        return f"{self.symbol} - {self.date}"

    class Meta:
        verbose_name = "ETF 数据 ETF2022_2026"
        verbose_name_plural = "ETF 数据 ETF2022_2026"
        ordering = ['-date']

from django.db import models

class ETFInfo(models.Model):
    symbol = models.CharField(max_length=10, verbose_name="ETF Symbol", unique=True)
    name = models.CharField(max_length=100, verbose_name="ETF 名称")
    code = models.CharField(max_length=30, verbose_name="ETF 代码", blank=True, null=True)

    def __str__(self):
        if self.code:
            return f"{self.symbol} - {self.name} - {self.code}"
        return f"{self.symbol} - {self.name}"

    class Meta:
        verbose_name = "ETF 信息"
        verbose_name_plural = "ETF 信息"