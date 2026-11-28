# Fabric notebook source


# CELL ********************

"""Reusable metadata-driven transformation framework for Fabric notebooks."""

__all__ = ["TransformationEngine"]


def __getattr__(name: str):
    """Lazily import Spark-dependent engine objects."""

    if name == "TransformationEngine":
        from framework.engine.transformation_engine import TransformationEngine

        return TransformationEngine
    raise AttributeError(name)
