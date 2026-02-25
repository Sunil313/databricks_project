from pyspark.sql.functions import rand, randn

from pyspark.sql.functions import mean, min, max

from pyspark.sql.functions import struct
# Create a DataFrame with one int column and 10 rows.
df = sqlContext.range(0, 10)
df.show()



display(df)



# Generate two other columns using uniform distribution and normal distribution.
df.select("id", rand(seed=10).alias("uniform"), randn(seed=27).alias("normal")).show()


display(df.select("id", rand(seed=10).alias("uniform"), randn(seed=27).alias("normal")))




# A slightly different way to generate the two random columns
df = sqlContext.range(0, 10).withColumn('uniform', rand(seed=10)).withColumn('normal', randn(seed=27))
#df.describe().show()
display(df.describe())




#df.describe('uniform', 'normal').show()
display(df.describe('uniform', 'normal'))



#df.select([mean('uniform'), min('uniform'), max('uniform')]).show()
display(df.select([mean('uniform'), min('uniform'), max('uniform')]))



from pyspark.sql.functions import rand
df = sqlContext.range(0, 10).withColumn('rand1', rand(seed=10)).withColumn('rand2', rand(seed=27))




df.stat.cov('rand1', 'rand2')



df.stat.cov('id', 'id')



df.stat.corr('rand1', 'rand2')



df.stat.corr('id', 'id')




# Create a DataFrame with two columns (name, item)
names = ["Alice", "Bob", "Mike"]
items = ["milk", "bread", "butter", "apples", "oranges"]
df = sqlContext.createDataFrame([(names[i % 3], items[i % 5]) for i in range(100)], ["name", "item"])

# Take a look at the first 10 rows.
#df.show(10)
display(df.limit(10))



#df.stat.crosstab("name", "item").show()
display(df.stat.crosstab("name", "item"))



df = sqlContext.createDataFrame([(1, 2, 3) if i % 2 == 0 else (i, 2 * i, i % 4) for i in range(100)], ["a", "b", "c"])
# df.show(10)
display(df.limit(10))


# Register as a temp table to run SQL statements below
df.registerTempTable("df")




freq = df.stat.freqItems(["a", "b", "c"], 0.4)
freq.collect()[0]




freq = df.withColumn('ab', struct('a', 'b')).stat.freqItems(['ab'], 0.4)
freq.collect()[0]



from pyspark.sql.functions import *
df = sqlContext.range(0, 10).withColumn('uniform', rand(seed=10) * 3.14)

# you can reference a column or supply the column name
mathfun = df.select('uniform',\
          toDegrees('uniform'),\
          (pow(cos(df['uniform']), 2) + pow(sin(df.uniform), 2)). \
          alias("cos^2 + sin^2"))

# display
display(mathfun)