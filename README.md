# MLOps Engineering Technical Assessment

## Project Overview
This project implements a miniature MLOps-style pipeline that demonstrates:
- Reproducibility using configuration files
- Rolling statistics computation
- Signal generation
- Structured JSON metrics output
- Comprehensive logging
- Docker-based batch execution

---

## Setup Instructions

Install dependencies locally:

pip install -r requirements.txt

---

## Local Execution

Run the pipeline locally:

python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log

---

## Docker Instructions

Build the Docker image:

docker build -t mlops .

Run the container:

docker run --rm mlops

---

## Expected Output (metrics.json)

{
    "version": "v1",
    "rows_processed": 10000,
    "metric": "signal_rate",
    "value": 0.4990,
    "latency_ms": 127,
    "seed": 42,
    "status": "success"
}

---

## Dependencies

- pandas
- numpy
- pyyaml

---

## Reproducibility

The pipeline uses a fixed random seed from config.yaml to ensure deterministic results across runs.