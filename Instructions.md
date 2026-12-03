

## Run `python hello.py` Without installing separate pyspark library
```bash
    export SPARK_HOME=/opt/spark
    export PYTHONPATH="$(printf '%s:' /opt/spark/python/lib/*.zip)${PYTHONPATH:+:$PYTHONPATH}"
    export PYSPARK_PYTHON=python
    export PYSPARK_DRIVER_PYTHON=python
```