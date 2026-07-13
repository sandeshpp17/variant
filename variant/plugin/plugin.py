"""MkDocs plugin implementation for Variant platform."""

import json
from pathlib import Path
from typing import Any

from mkdocs.config import Config
from mkdocs.config.base import Config as MkDocsConfig
from mkdocs.config.config_options import Type
from mkdocs.plugins import BasePlugin
from mkdocs.structure.files import Files
from mkdocs.structure.pages import Page

from variant.models import Product, Version


class VariantPluginConfig(Config):
    """Configuration options for the Variant plugin."""

    product = Type(dict, default={})
    version = Type(dict, default={})
    aliases = Type(list, default=[])


class VariantPlugin(BasePlugin[VariantPluginConfig]):
    """MkDocs plugin for enriching documentation builds with product/version metadata.

    This plugin validates configuration, generates metadata JSON during the build,
    and injects metadata into the generated site. It does not handle deployment,
    repository management, or publishing.
    """

    def __init__(self) -> None:
        """Initialize the plugin with empty metadata."""
        super().__init__()
        self.product: Product | None = None
        self.version: Version | None = None
        self.metadata: dict[str, Any] = {}

    def on_config(self, config: MkDocsConfig) -> MkDocsConfig | None:
        """Validate and process the plugin configuration.

        Args:
            config: The MkDocs configuration object.

        Returns:
            The (potentially modified) MkDocs configuration.
        """
        # Validate required fields
        product_config = self.config.product
        version_config = self.config.version

        if not product_config.get("id"):
            raise ValueError("Product 'id' is required in variant plugin configuration")
        if not product_config.get("name"):
            raise ValueError("Product 'name' is required in variant plugin configuration")
        if not version_config.get("id"):
            raise ValueError("Version 'id' is required in variant plugin configuration")
        if not version_config.get("title"):
            raise ValueError("Version 'title' is required in variant plugin configuration")

        # Create strongly-typed models
        self.product = Product(
            id=product_config["id"],
            name=product_config["name"],
            description=product_config.get("description"),
            owner=product_config.get("owner"),
            category=product_config.get("category"),
        )

        # Handle aliases from both version config and top-level aliases
        aliases = version_config.get("aliases", [])
        if self.config.aliases:
            aliases = list(set(aliases + self.config.aliases))

        self.version = Version(
            id=version_config["id"],
            title=version_config["title"],
            aliases=aliases,
            release_date=version_config.get("release_date"),
            status=version_config.get("status", "released"),
            )

        # Build metadata dict for use during build
        self.metadata = {
            "product": self.product.model_dump(exclude_none=True),
            "version": self.version.model_dump(exclude_none=True),
        }

        return config

    def on_post_build(self, config: MkDocsConfig) -> None:
        """Generate and write the metadata JSON file after the build.

        Args:
            config: The MkDocs configuration object.
        """
        if not self.metadata:
            return

        site_dir = Path(config["site_dir"])
        metadata_file = site_dir / "variant-metadata.json"

        metadata_file.parent.mkdir(parents=True, exist_ok=True)
        metadata_file.write_text(json.dumps(self.metadata, indent=2))

    def on_page_context(
        self, context: dict[str, Any], page: Page, config: MkDocsConfig, nav: Any
    ) -> dict[str, Any]:
        """Inject metadata into each page's template context.

        Args:
            context: The template context dictionary.
            page: The current page being processed.
            config: The MkDocs configuration object.
            nav: The navigation structure (unused but required by MkDocs API).

        Returns:
            The updated template context.
        """
        context["variant"] = self.metadata
        return context