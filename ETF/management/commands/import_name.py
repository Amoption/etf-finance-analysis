from django.conf import settings
from django.core.management.base import BaseCommand
import csv
import os
from ETF.models import ETFInfo


class Command(BaseCommand):
    help = 'Load ETF data from CSV file into ETFInfo model'

    def handle(self, *args, **options):
        deleted_name, _ = ETFInfo.objects.all().delete()
        self.stdout.write(self.style.SUCCESS(f"已删除 {deleted_name} 条 ETF_name 数据。"))
        csv_file_path = os.path.join(settings.BASE_DIR, 'static/ETF/ETF_data_name.csv')  # 注意路径拼写错误，应为 static 而不是 satic
        self.stdout.write(self.style.SUCCESS(f"Loading data from {csv_file_path}"))

        with open(csv_file_path, mode='r', encoding='utf-8') as csv_file:
            csv_reader = csv.reader(csv_file)
            next(csv_reader)  # 跳过表头（如果有）
            for row in csv_reader:
                symbol = row[0].strip().replace("ETF Symbol:", "").strip()
                name = row[1].strip().replace("ETF Name:", "").strip()
                code = row[2].strip() if len(row) > 2 else None  # 获取 code 字段，如果不存在则为 None

                if symbol and name:
                    try:
                        # 使用 get_or_create 方法插入数据，同时更新 code 字段
                        obj, created = ETFInfo.objects.get_or_create(
                            symbol=symbol,
                            defaults={'name': name, 'code': code}
                        )
                        if created:
                            self.stdout.write(self.style.SUCCESS(f"Added: {symbol} - {name} - {code}"))
                        else:
                            # 如果对象已存在，更新 name 和 code 字段
                            obj.name = name
                            obj.code = code
                            obj.save()
                            self.stdout.write(self.style.SUCCESS(f"Updated: {symbol} - {name} - {code}"))
                    except Exception as e:
                        self.stdout.write(self.style.ERROR(f"Failed to add {symbol}: {e}"))