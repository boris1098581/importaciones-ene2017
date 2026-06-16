# verificar_entorno.py
# Script de verificación del entorno del proyecto

from pyspark.sql import SparkSession
import openpyxl
import sys

print('='*50)
print('VERIFICACIÓN DEL ENTORNO')
print('='*50)
print(f'Python:   {sys.version.split()[0]}')
print(f'openpyxl: {openpyxl.__version__}')

spark = SparkSession.builder \
    .appName('VerificacionEntorno') \
    .getOrCreate()

print(f'PySpark:  {spark.version}')
print('='*50)
print('✓ Entorno listo para Ingeniería de Datos I 2026')
print('='*50)

spark.stop()