from abc import ABC, abstractmethod


class TextExporter(ABC):
    @abstractmethod
    def export_text(self, data):
        pass


class ChartExporter(ABC):
    @abstractmethod
    def export_chart(self, numbers):
        pass


class CsvExporter(TextExporter):
    def export_text(self, data):
        print(f'Запись в CSV: {data}')


class PdfExporter(TextExporter, ChartExporter):
    def export_text(self, data):
        print(f'Запись текста в PDF: {data}')

    def export_chart(self, numbers):
        print(f'Отрисовка графика в PDF по данным: {numbers}')


class ReportCalculator(ABC):
    @abstractmethod
    def calculate(self, values):
        pass


class SumCalculator(ReportCalculator):
    def calculate(self, values):
        return f'Сумма: {sum(values)}'


class AvgCalculator(ReportCalculator):
    def calculate(self, values):
        if not values:
            return 'Среднее: 0'
        return f'Среднее: {sum(values) / len(values)}'


class MaxCalculator(ReportCalculator):
    def calculate(self, values):
        return f'Максимум: {max(values)}'


class Storage(ABC):
    @abstractmethod
    def save_file(self, content):
        pass


class LocalStorage(Storage):
    def save_file(self, content):
        print(f'Файл сохранен на диск: {content}')


class CloudStorage(Storage):
    def save_file(self, content):
        print(f'Файл загружен в облако AWS S3: {content}')


class ReportManager:
    def __init__(self, storage):
        self.storage = storage

    def create_report(
        self,
        calculator,
        values,
        text_exporter,
        chart_exporter=None,
    ):
        result = calculator.calculate(values)
        text_exporter.export_text(result)

        if chart_exporter is not None:
            chart_exporter.export_chart(values)

        self.storage.save_file(result)


if __name__ == '__main__':
    local_storage = LocalStorage()
    cloud_storage = CloudStorage()

    csv_exporter = CsvExporter()
    pdf_exporter = PdfExporter()

    manager_local = ReportManager(storage=local_storage)
    manager_local.create_report(
        calculator=SumCalculator(),
        values=[10, 20, 30],
        text_exporter=csv_exporter,
    )

    manager_cloud = ReportManager(storage=cloud_storage)
    manager_cloud.create_report(
        calculator=MaxCalculator(),
        values=[10, 20, 30],
        text_exporter=pdf_exporter,
        chart_exporter=pdf_exporter,
    )
