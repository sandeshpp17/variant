"""Data models for Variant platform."""

from .product import Product
from .version import Version, VersionStatus

__all__ = ["Product", "Version", "VersionStatus"]