from django.core.management.base import BaseCommand
from ExRate.models import YuanExchange


class Command(BaseCommand):
    help = "删除汇率所有数据"

    def handle(self, *args, **options):
        # 删除 ETF2017_2021 模型的所有数据
        deleted_count, _ = YuanExchange.objects.all().delete()
        self.stdout.write(self.style.SUCCESS(f"已删除 {deleted_count} 条 人民币汇率数据 数据。"))


        self.stdout.write(self.style.SUCCESS("所有指定模型的数据已成功删除！"))