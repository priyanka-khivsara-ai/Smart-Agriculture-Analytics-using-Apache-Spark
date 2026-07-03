# Use the official Bitnami Spark image which includes Java and Spark
FROM bitnami/spark:3.5.0

# Switch to root to install python dependencies
USER root

# Set working directory
WORKDIR /app

# Copy requirement and install
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copy the source code and dataset
COPY app.py /app/
COPY Crop_recommendation.csv /app/

# Switch back to the non-root user
USER 1001

# Command to run the Spark application
CMD ["spark-submit", "--master", "local[*]", "app.py"]
