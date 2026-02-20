import argparse
import pandas as pd
import numpy as np
import yaml
import json
import time
import logging
import os
import sys

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--log-file", required=True)
    args = parser.parse_args()

    start_time = time.time()

    # Setup logging
    logging.basicConfig(
        filename=args.log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    logging.info("Job started")

    try:
        # Load config
        if not os.path.exists(args.config):
            raise Exception("Config file not found")

        with open(args.config, "r") as f:
            config = yaml.safe_load(f)

        seed = config.get("seed")
        window = config.get("window")
        version = config.get("version")

        if seed is None or window is None or version is None:
            raise Exception("Invalid config file structure")

        np.random.seed(seed)

        logging.info(f"Config loaded: seed={seed}, window={window}, version={version}")

        # Check input file
        if not os.path.exists(args.input):
            raise Exception("Input file not found")

        df = pd.read_csv(args.input)

        if df.empty:
            raise Exception("Input CSV is empty")

        if "close" not in df.columns:
            raise Exception("Missing 'close' column in dataset")

        logging.info(f"Data loaded: {len(df)} rows")

        # Rolling mean
        df["rolling_mean"] = df["close"].rolling(window=window).mean()
        logging.info(f"Rolling mean calculated with window={window}")

        # Signals
        df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)
        logging.info("Signals generated")

        rows_processed = len(df)
        signal_rate = df["signal"].mean()

        latency_ms = int((time.time() - start_time) * 1000)

        metrics = {
            "version": version,
            "rows_processed": rows_processed,
            "metric": "signal_rate",
            "value": float(signal_rate),
            "latency_ms": latency_ms,
            "seed": seed,
            "status": "success"
        }

        with open(args.output, "w") as f:
            json.dump(metrics, f, indent=4)

        logging.info(f"Metrics: signal_rate={signal_rate}, rows_processed={rows_processed}")
        logging.info(f"Job completed successfully in {latency_ms}ms")

        print(json.dumps(metrics, indent=4))
        sys.exit(0)

    except Exception as e:
        error_output = {
            "version": "v1",
            "status": "error",
            "error_message": str(e)
        }

        with open(args.output, "w") as f:
            json.dump(error_output, f, indent=4)

        logging.error(str(e))
        print(json.dumps(error_output, indent=4))
        sys.exit(1)

if __name__ == "__main__":
    main()