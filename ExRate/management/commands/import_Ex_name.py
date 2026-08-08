import csv
import os

from django.conf import settings

from ExRate.models import Currency_name  # 请将 your_app 替换为你的应用名称

# 设置 Django 环境
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "your_project.settings")  # 请将 your_project 替换为你的项目名称
import django
django.setup()

def import_currencies_from_csv(file_path):
    with open(file_path, 'r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            code = row['code']
            name = row['name']
            # 创建 Currency_name 实例并保存到数据库
            currency, created = Currency_name.objects.get_or_create(
                code=code,
                defaults={'name': name}
            )
            if created:
                print(f"成功创建货币: {currency}")
            else:
                print(f"货币 {currency} 已存在，未创建。")


csv_file_path = os.path.join(settings.BASE_DIR, 'static/Ex/Ex_name.csv')
import_currencies_from_csv(csv_file_path)