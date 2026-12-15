
import pandas as pd
from pathlib import Path

# Основная папка проекта
BASE_DIR = Path(__file__).resolve().parent.parent

# Пути к файлам
csv_path = BASE_DIR / "data" / "raw" / "sales.csv"
excel_path = BASE_DIR / "data" / "raw" / "sales.xlsx"

# Чтение исходных данных
df = pd.read_csv(csv_path)

# Создание Excel-файла
if excel_path.exists():
    print("Excel-файл уже существует.")
else:
    df.to_excel(
        excel_path,
        sheet_name="Продажи",
        index=False,
        engine="openpyxl"
    )

    print("Excel-файл успешно создан!")
    print(f"Количество записей: {len(df)}")
    print(f"Путь к файлу: {excel_path}")

