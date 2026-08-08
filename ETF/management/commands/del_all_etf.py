from django.core.management.base import BaseCommand
from ETF.models import ETF2012_2016, ETF2017_2021, ETF2022_2026


class Command(BaseCommand):
    help = "删除除了ETFInfo模型之外的所有模型数据"

    def handle(self, *args, **options):
        # 删除 ETF2012_2016 模型的所有数据
        deleted_count_2012_2016, _ = ETF2012_2016.objects.all().delete()
        self.stdout.write(self.style.SUCCESS(f"已删除 {deleted_count_2012_2016} 条 ETF2012_2016 数据。"))

        # 删除 ETF2017_2021 模型的所有数据
        deleted_count_2017_2021, _ = ETF2017_2021.objects.all().delete()
        self.stdout.write(self.style.SUCCESS(f"已删除 {deleted_count_2017_2021} 条 ETF2017_2021 数据。"))

        # 删除 ETF2022_2026 模型的所有数据
        deleted_count_2022_2026, _ = ETF2022_2026.objects.all().delete()
        self.stdout.write(self.style.SUCCESS(f"已删除 {deleted_count_2022_2026} 条 ETF2022_2026 数据。"))

        self.stdout.write(self.style.SUCCESS("所有指定模型的数据已成功删除！"))