from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.ml.feature import VectorAssembler, StringIndexer
from pyspark.ml.classification import RandomForestClassifier
from pyspark.ml.evaluation import MulticlassClassificationEvaluator
import time

def main():
    # Q1. Spark Initialization
    print("--- Q1. Spark Initialization ---")
    spark = SparkSession.builder \
        .appName("SmartAgriculture") \
        .master("local[*]") \
        .getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")
    print("Spark is ready!")
    
    # Load dataset
    df = spark.read.csv("Crop_recommendation.csv", header=True, inferSchema=True)
    df.printSchema()
    
    # Q2. RDD Implementation
    print("\n--- Q2. RDD Implementation ---")
    crop_rdd = df.rdd
    rice_rdd = crop_rdd.filter(lambda row: row['label'] == 'rice')
    print(f"Total number of rice records: {rice_rdd.count()}")
    
    # Q3. Key-Value Operations
    print("\n--- Q3. Key-Value Operations ---")
    kv_rdd = crop_rdd.map(lambda row: (row['label'], 1))
    crop_counts_rdd = kv_rdd.reduceByKey(lambda a, b: a + b)
    crop_counts_rdd.persist()
    print(f"Total distinct crops: {crop_counts_rdd.count()}")
    
    # Q4. Spark DataFrame Operations
    print("\n--- Q4. Spark DataFrame Operations ---")
    summary_df = df.groupBy("label").agg(
        F.round(F.avg("temperature"), 2).alias("avg_temp"),
        F.round(F.avg("humidity"), 2).alias("avg_humidity")
    )
    summary_df.show(5)
    
    # Q5. Exploratory Data Analysis and Spark SQL
    print("\n--- Q5. Exploratory Data Analysis and Spark SQL ---")
    df.createOrReplaceTempView("crop_data")
    spark.sql("""
        SELECT label AS crop_type, COUNT(*) AS total_records, 
               ROUND(AVG(temperature), 2) AS avg_temp, ROUND(AVG(rainfall), 2) AS avg_rainfall
        FROM crop_data GROUP BY label ORDER BY total_records DESC
    """).show(5)
    
    # Q6. ETL Pipeline
    print("\n--- Q6. ETL Pipeline ---")
    transformed_df = df.withColumn("N_P_ratio", F.round(df["N"] / df["P"], 2)) \
                       .filter((df["temperature"] >= 10) & (df["temperature"] <= 40))
    transformed_df.write.mode("overwrite").parquet("central_agriculture_repository")
    print("Data successfully transformed and loaded to repository (central_agriculture_repository).")
    
    # Q7. Machine Learning Implementation
    print("\n--- Q7. Machine Learning Implementation ---")
    indexer = StringIndexer(inputCol="label", outputCol="label_index")
    df_indexed = indexer.fit(df).transform(df)
    
    feature_cols = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
    assembler = VectorAssembler(inputCols=feature_cols, outputCol="features")
    ml_data = assembler.transform(df_indexed).select("features", "label_index")
    
    train_data, test_data = ml_data.randomSplit([0.8, 0.2], seed=42)
    rf = RandomForestClassifier(featuresCol="features", labelCol="label_index", numTrees=10)
    model = rf.fit(train_data)
    
    predictions = model.transform(test_data)
    evaluator = MulticlassClassificationEvaluator(labelCol="label_index", predictionCol="prediction", metricName="accuracy")
    accuracy = evaluator.evaluate(predictions)
    print(f"Test Accuracy for Crop Prediction Model: {accuracy * 100:.2f}%")

if __name__ == "__main__":
    main()
