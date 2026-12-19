import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.db import connection

try:
    with connection.cursor() as cursor:
        cursor.execute("SELECT DB_NAME()")
        print("Подключение успешно!")
        print("Текущая база данных:", cursor.fetchone()[0])
except Exception as error:
    print("Ошибка подключения:")
    print(error)