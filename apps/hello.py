
from pyspark.sql import SparkSession 

from pyspark.sql import functions as F 

schema = ['Name', 'Id']
data = [('ahmed', 209), ('ali', 23), ('omar', 349)]

spark = SparkSession.builder.appName('Hello App').getOrCreate()


df = spark.createDataFrame(data, schema)

df.show()


orders = spark.read.csv('../data/orders.csv', inferSchema=True)

orders.printSchema()
orders.show()


orders.explain(extended=True)
print(''.join('*'*30))
orders.explain(mode='formatted')
print(''.join('*'*30))
orders.explain(mode='codegen')
print(''.join('*'*30))
orders.explain(mode='cost')