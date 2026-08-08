import os
import pandas as pd
from django.core.management.base import BaseCommand
from django.conf import settings
from ETF.models import ETF2012_2016, ETF2017_2021, ETF2022_2026
from decimal import Decimal

class Command(BaseCommand):
    help = 'Import ETF data from CSV file'

    def handle(self, *args, **kwargs):
        csv_file_path = os.path.join(settings.BASE_DIR, 'static/ETF/ETF_data2.csv')  # 使用绝对路径

        if not os.path.exists(csv_file_path):
            self.stdout.write(self.style.ERROR(f"文件不存在: {csv_file_path}"))
            return

        # 使用 Pandas 读取 CSV 文件
        self.stdout.write(self.style.WARNING("开始读取 CSV 文件..."))
        try:
            # 读取 CSV 文件，自动处理日期列，允许空值
            df = pd.read_csv(csv_file_path, parse_dates=['日期'], dtype={
                '开盘': float, '收盘': float, '最高': float, '最低': float,
                '成交量': float, '成交额': float,  # 使用 float 类型避免转换错误
                '振幅': float, '涨跌幅': float, '涨跌额': float, '换手率': float
            })
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"读取 CSV 文件时出错: {e}"))
            return

        # 检查数据类型
        self.stdout.write(self.style.WARNING("检查数据类型..."))
        self.stdout.write(str(df.info()))

        # 填充空值（可选）
        df.fillna({
            '成交量': 0, '成交额': 0,  # 将空值填充为 0
            '振幅': 0.0, '涨跌幅': 0.0, '涨跌额': 0.0, '换手率': 0.0
        }, inplace=True)

        # 转换数据类型（可选）
        df['成交量'] = df['成交量'].astype(int)
        df['成交额'] = df['成交额'].astype(int)

        self.stdout.write(self.style.WARNING("CSV 文件读取完成，开始导入数据库..."))
        # 按年份分组并批量插入数据
        for year, group in df.groupby(df['日期'].dt.year):
            if 2012 <= year <= 2016:
                model_class = ETF2012_2016
            elif 2017 <= year <= 2021:
                model_class = ETF2017_2021
            elif 2022 <= year <= 2026:
                model_class = ETF2022_2026
            else:
                self.stdout.write(self.style.WARNING(f"跳过不支持的年份: {year}"))
                continue

            # 将 Pandas DataFrame 转换为 Django 模型对象列表
            etf_objects = [
                model_class(
                    date=row['日期'],
                    open_price=Decimal(str(row['开盘'])),
                    close_price=Decimal(str(row['收盘'])),
                    high_price=Decimal(str(row['最高'])),
                    low_price=Decimal(str(row['最低'])),
                    volume=row['成交量'],
                    turnover=row['成交额'],
                    amplitude=Decimal(str(row['振幅'])),
                    change_percentage=Decimal(str(row['涨跌幅'])),
                    change_amount=Decimal(str(row['涨跌额'])),
                    turnover_rate=Decimal(str(row['换手率'])),
                    symbol=row['ETF Symbol']
                ) for _, row in group.iterrows()
            ]

            # 批量插入数据
            model_class.objects.bulk_create(etf_objects, batch_size=1000)

        self.stdout.write(self.style.SUCCESS('ETF 数据导入完成！'))