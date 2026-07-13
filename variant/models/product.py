"""Product model for the Variant platform."""

from pydantic import BaseModel, Field


class Product(BaseModel):
    """Represents a product in the Variant documentation platform.

    Products are the top-level organizational unit for documentation.
    Each product can have multiple versions.
    """

    id: str = Field(..., description="Unique identifier for the product")
    name: str = Field(..., description="Human-readable name of the product")
    description: str | None = Field(None, description="Optional product description")
    owner: str | None = Field(None, description="Team or individual owning this product")
    category: str | None = Field(None, description="Product category for organization")

    model_config = {"frozen": True}