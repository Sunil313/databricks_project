'''sc      # SparkContext
spark   # SparkSession
sqlContext
dbutils '''

# print file system location
display(dbutils.fs.ls("/databricks-datasets/samples/docs/"))

# textFile RDD to read the README.md file
txtfile = sc.textFile("/databricks-datasets/samples/docs/README.md")

txtfile.count()

txtfile.first()

rows = txtfile.filter(lambda line: "Spark" in line)

rows.count()

rows.take(5)