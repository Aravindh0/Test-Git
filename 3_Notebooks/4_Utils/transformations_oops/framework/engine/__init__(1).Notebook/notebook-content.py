# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   }
# META }

# CELL ********************

"""Engine components for transformation orchestration."""

__all__ = ["TransformationEngine"]


def __getattr__(name: str):
    """Lazily import Spark-dependent engine objects."""

    if name == "TransformationEngine":
        from framework.engine.transformation_engine import TransformationEngine

        return TransformationEngine
    raise AttributeError(name)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
