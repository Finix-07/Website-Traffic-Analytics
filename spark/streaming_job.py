from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *
from elasticsearch import Elasticsearch
import json

spark = SparkSession.builder \
    .appName("WebTrafficAnalytics") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

# Initialize Elasticsearch client
es = Elasticsearch("http://elasticsearch:9200")

schema = StructType() \
    .add("timestamp", StringType()) \
    .add("ip", StringType()) \
    .add("url", StringType()) \
    .add("status", StringType()) \
    .add("response_size", StringType())

kafka_df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "kafka:9092") \
    .option("subscribe", "web-traffic") \
    .option("startingOffsets", "earliest") \
    .load()

logs = kafka_df.selectExpr("CAST(value AS STRING)") \
    .select(from_json(col("value"), schema).alias("data")) \
    .select("data.*")

# Use current timestamp instead of CSV timestamp for real-time simulation
logs = logs.withColumn("timestamp", current_timestamp())

# Function to write raw logs and aggregations to Elasticsearch
def write_to_elasticsearch(batch_df, batch_id):
    try:
        rows = batch_df.collect()
        
        # Write raw logs with all fields
        for row in rows:
            doc = {
                "timestamp": row["timestamp"].isoformat() if row["timestamp"] else None,
                "ip": row["ip"],
                "url": row["url"],
                "status": row["status"],
                "response_size": row["response_size"]
            }
            es.index(index="traffic_metrics", document=doc)
        
        print(f"Batch {batch_id}: Indexed {len(rows)} documents")
    except Exception as e:
        print(f"Error in batch {batch_id}: {str(e)}")

query = logs.writeStream \
    .outputMode("append") \
    .foreachBatch(write_to_elasticsearch) \
    .option("checkpointLocation", "/tmp/checkpoints") \
    .start()

query.awaitTermination()