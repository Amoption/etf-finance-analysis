import csv
import os
from datetime import datetime

from django.conf import settings
from django.core.management.base import BaseCommand
from ExRate.models import YuanExchange  # 替换为你的应用名称

class Command(BaseCommand):
    help = "Import exchange rates from a CSV file"

    def handle(self, *args, **options):
        # 指定 CSV 文件路径
        csv_file_path = os.path.join(settings.BASE_DIR, 'static/Ex/Ex_yuan.csv')  # 替换为你的文件路径
        if not os.path.exists(csv_file_path):
            self.stdout.write(self.style.ERROR(f"文件不存在: {csv_file_path}"))
            return

            # 使用 Pandas 读取 CSV 文件
        self.stdout.write(self.style.WARNING("开始读取 CSV 文件..."))
        with open(csv_file_path, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    # 提取日期
                    date = datetime.strptime(row["日期"], "%Y-%m-%d").date()

                    # 创建或更新数据
                    exchange, created = YuanExchange.objects.update_or_create(
                        date=date,
                        defaults={
                            "usd": self.parse_decimal(row["美元"]),
                            "eur": self.parse_decimal(row["欧元"]),
                            "jpy": self.parse_decimal(row["日元"]),
                            "hkd": self.parse_decimal(row["港元"]),
                            "gbp": self.parse_decimal(row["英镑"]),
                            "aud": self.parse_decimal(row["澳元"]),
                            "nzd": self.parse_decimal(row["新西兰元"]),
                            "sgd": self.parse_decimal(row["新加坡元"]),
                            "chf": self.parse_decimal(row["瑞士法郎"]),
                            "cad": self.parse_decimal(row["加元"]),
                            "myr": self.parse_decimal(row["林吉特"]),
                            "rub": self.parse_decimal(row["卢布"]),
                            "zar": self.parse_decimal(row["兰特"]),
                            "krw": self.parse_decimal(row["韩元"]),
                            "aed": self.parse_decimal(row["迪拉姆"]),
                            "sar": self.parse_decimal(row["里亚尔"]),
                            "huf": self.parse_decimal(row["福林"]),
                            "pln": self.parse_decimal(row["兹罗提"]),
                            "dkk": self.parse_decimal(row["丹麦克朗"]),
                            "sek": self.parse_decimal(row["瑞典克朗"]),
                            "nok": self.parse_decimal(row["挪威克朗"]),
                            "lila": self.parse_decimal(row["里拉"]),
                            "mxn": self.parse_decimal(row["比索"]),
                            "thb": self.parse_decimal(row["泰铢"]),
                            "mop": self.parse_decimal(row["澳门元"]),
                        }
                    )
                    if created:
                        self.stdout.write(self.style.SUCCESS(f"Created: {exchange}"))
                    else:
                        self.stdout.write(self.style.SUCCESS(f"Updated: {exchange}"))
                except KeyError as e:
                    self.stdout.write(self.style.ERROR(f"KeyError: {e}"))
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f"Error: {e}"))

    @staticmethod
    def parse_decimal(value):
        """将字符串转换为 Decimal，如果为空则返回 None"""
        return float(value) if value.strip() else None