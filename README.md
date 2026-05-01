# Apache Spark (PySpark) - Tool Presentation

## 1. What is this tool?
Apache Spark is a unified analytics engine for large-scale data processing. It provides high-level APIs in Java, Scala, Python (PySpark), and R. Spark solves the performance bottlenecks of traditional disk-based systems (like Hadoop MapReduce) by processing data **in-memory**, making it up to 100x faster for certain workloads. In a modern Data Engineering pipeline, it acts as a heavy-duty engine for the **Transformation (T)** layer.

## 2. Prerequisites
To run this project, you need the following installed on your machine:
* **Docker** (Engine v20.10+)
* **Docker Compose** (v2.0+)
* *(Note: No local Python or Spark installation is required, as everything runs isolated inside Docker containers).*

## 3. Installation
1. Clone this repository to your local machine.
2. Open your terminal, navigate to the project root directory, and run the following copy-pasteable command to spin up the Spark Master and Worker nodes:
```bash
docker-compose up -d
```
3. Wait a few seconds and verify that the containers (`spark-master` and `spark-worker`) are running:
```bash
docker ps
```
*(Optional: You can monitor the cluster health and active workers by visiting the Spark Web UI at `http://localhost:8080` in your browser).*

## 4. Running the example
Once the cluster is up and running, execute the PySpark ETL script directly inside the `spark-master` container using the exact command below:
```bash
docker exec -it spark-master spark-submit /src/pyspark_demo.py
```

## 5. Expected output
When you run the script, Spark will read the CSV file, apply transformations (filtering salaries > 5000 and grouping by department), and save the results. You will see the following observable output in your terminal:
```text
--- Veri Okunuyor (Extraction) ---
+---+--------+-----------+------+
| id|    name| department|salary|
+---+--------+-----------+------+
|  1|   Ahmet|Engineering|  6000|
|  2|    Ayse|  Marketing|  4500|
|  3|  Mehmet|Engineering|  7500|
|  4|   Fatma|      Sales|  4000|
|  5|     Ali|Engineering|  5500|
|  6|  Zeynep|  Marketing|  6200|
+---+--------+-----------+------+
only showing top 20 rows

--- Veri Donusturuluyor (Transformation) ---
+-----------+-----+
| department|count|
+-----------+-----+
|Engineering|   11|
|  Marketing|    8|
+-----------+-----+

--- Veri Kaydediliyor (Loading) ---
--- Islem Basariyla Tamamlandi ---
```

**Note on Output Files:** To avoid Host-to-Container volume permission conflicts (`chmod` operation not permitted) commonly experienced on Windows/WSL environments during the write phase, the resulting partitioned JSON files are intentionally saved to the isolated `/tmp/output_json` directory inside the container instead of the mounted host volume.

## 6. AI usage disclosure
* AI tools (Gemini) were used to draft the initial structure of the Beamer LaTeX presentation, generate boilerplate code for the `docker-compose.yml` (utilizing the `bitnamilegacy` image repository to bypass recent Docker Hub registry issues), and assist in structuring this README according to the course guidelines. 
* Furthermore, AI was used to troubleshoot and resolve a WSL2 volume mounting permission error during the data loading phase. All generated code and text were reviewed, tested, and executed by the student to ensure technical accuracy and full reproducibility.