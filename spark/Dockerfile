FROM apache/spark:3.5.0

USER root

WORKDIR /app

RUN pip install elasticsearch==8.12.0

COPY streaming_job.py .

CMD ["/opt/spark/bin/spark-submit", "--master", "spark://spark-master:7077", "--packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0", "streaming_job.py"]