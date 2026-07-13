"""Tests for the Variant MkDocs plugin."""

import json
import tempfile
from pathlib import Path

import pytest
from mkdocs.config import load_config
from mkdocs.commands.build import build

from variant.plugin import VariantPlugin, VariantPluginConfig


class TestVariantPlugin:
    """Test suite for VariantPlugin."""

    def test_plugin_loads(self) -> None:
        """Test that the plugin can be imported and instantiated."""
        plugin = VariantPlugin()
        assert plugin is not None
        assert plugin.product is None
        assert plugin.version is None

    def test_valid_config_creates_models(self) -> None:
        """Test that valid configuration creates proper models."""
        plugin = VariantPlugin()
        plugin.config = VariantPluginConfig()
        plugin.config.product = {"id": "payments", "name": "Payments API"}
        plugin.config.version = {"id": "2.0", "title": "2.0"}
        plugin.config.aliases = ["latest", "stable"]

        # Create a minimal config for testing
        mkdocs_config = {"site_name": "Test", "site_dir": "site"}
        plugin.on_config(mkdocs_config)  # type: ignore[arg-type]

        assert plugin.product is not None
        assert plugin.product.id == "payments"
        assert plugin.product.name == "Payments API"

        assert plugin.version is not None
        assert plugin.version.id == "2.0"
        assert plugin.version.title == "2.0"
        assert "latest" in plugin.version.aliases
        assert "stable" in plugin.version.aliases

        assert plugin.metadata["product"]["id"] == "payments"
        assert plugin.metadata["version"]["id"] == "2.0"

    def test_missing_product_id_raises(self) -> None:
        """Test that missing product ID raises validation error."""
        plugin = VariantPlugin()
        plugin.config = VariantPluginConfig()
        plugin.config.product = {"name": "Payments API"}
        plugin.config.version = {"id": "2.0", "title": "2.0"}

        mkdocs_config = {"site_name": "Test", "site_dir": "site"}
        with pytest.raises(ValueError, match="Product 'id' is required"):
            plugin.on_config(mkdocs_config)  # type: ignore[arg-type]

    def test_missing_version_id_raises(self) -> None:
        """Test that missing version ID raises validation error."""
        plugin = VariantPlugin()
        plugin.config = VariantPluginConfig()
        plugin.config.product = {"id": "payments", "name": "Payments API"}
        plugin.config.version = {"title": "2.0"}

        mkdocs_config = {"site_name": "Test", "site_dir": "site"}
        with pytest.raises(ValueError, match="Version 'id' is required"):
            plugin.on_config(mkdocs_config)  # type: ignore[arg-type]

    def test_metadata_written_to_file(self) -> None:
        """Test that metadata JSON is written during post-build."""
        with tempfile.TemporaryDirectory() as tmpdir:
            site_dir = Path(tmpdir) / "site"

            plugin = VariantPlugin()
            plugin.config = VariantPluginConfig()
            plugin.config.product = {"id": "payments", "name": "Payments API"}
            plugin.config.version = {"id": "2.0", "title": "2.0"}

            mkdocs_config = {"site_name": "Test", "site_dir": str(site_dir)}
            plugin.on_config(mkdocs_config)  # type: ignore[arg-type]
            plugin.on_post_build(mkdocs_config)  # type: ignore[arg-type]

            metadata_file = site_dir / "variant-metadata.json"
            assert metadata_file.exists()

            metadata = json.loads(metadata_file.read_text())
            assert metadata["product"]["id"] == "payments"
            assert metadata["version"]["id"] == "2.0"