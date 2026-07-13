# Variant

Multi-Product & Multi-Version Documentation Platform for MkDocs

Variant enables organizations to manage documentation for multiple products, repositories, and versions from a single portal. The core plugin enriches MkDocs builds with product/version metadata, while the CLI handles deployment and management.

## Features

- **MkDocs Plugin**: Injects product and version metadata into documentation builds
- **Multi-Product Support**: Manage documentation for multiple products from one portal
- **Version Management**: Support for versioned documentation with aliases (e.g., `latest`, `stable`)
- **Clean Architecture**: Plugin-based design with loose coupling between components
- **Extensible**: Designed to support multiple builders and storage providers

## Quick Start

### Plugin Usage

1. Install the package:

```bash
pip install variant
```

2. Add the plugin to your `mkdocs.yml`:

```yaml
plugins:
  - variant:
      product:
        id: payments
        name: Payments API
        description: Payment processing documentation
        owner: platform-team
        category: api
      version:
        id: "2.0"
        title: "Version 2.0"
        aliases: ["latest", "stable"]
        release_date: "2024-01-15"
        status: released
```

3. During build, Variant automatically generates `variant-metadata.json` in your site directory and injects metadata into page contexts:

```json
{
  "product": {
    "id": "payments",
    "name": "Payments API",
    "description": "Payment processing documentation",
    "owner": "platform-team",
    "category": "api"
  },
  "version": {
    "id": "2.0",
    "title": "Version 2.0",
    "aliases": ["latest", "stable"],
    "release_date": "2024-01-15",
    "status": "released"
  }
}
```

### CLI Usage

The CLI provides commands for building, deploying, and managing documentation:

```bash
# Build documentation for a product version
variant build --product payments --version 2.0

# Deploy built documentation
variant deploy --product payments --version 2.0

# Publish a version under an alias
variant publish --product payments --version 2.0 --alias latest

# Register products and versions
variant register --product payments --version 2.0

# List and manage products/versions
variant products --list
variant versions --product payments --list
```

## Installation

```bash
pip install variant
```

For development:
```bash
pip install -e ".[dev]"
```

## Plugin Configuration

### Required Configuration

- `product.id` - Unique identifier for the product
- `product.name` - Human-readable product name
- `version.id` - Unique identifier for this version
- `version.title` - Human-readable version title

### Optional Configuration

- `product.description` - Product description
- `product.owner` - Team or individual responsible for the product
- `product.category` - Product category for organization
- `version.aliases` - List of aliases (e.g., `["latest", "stable"]`)
- `version.release_date` - Release date string
- `version.status` - Version status (`draft`, `preview`, `alpha`, `beta`, `rc`, `released`, `deprecated`, `archived`)

### Top-Level Aliases

Aliases can also be specified at the plugin level:

```yaml
plugins:
  - variant:
      product:
        id: payments
        name: Payments API
      version:
        id: "2.0"
        title: "Version 2.0"
      aliases: ["latest"]  # Will be merged with version.aliases
```

## Development

### Environment Setup

- Python 3.12+ required
- Uses `pyproject.toml` for project configuration

### Common Commands

```bash
# Install dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run a single test
pytest tests/test_plugin.py::TestVariantPlugin::test_valid_config_creates_models

# Format and lint
ruff format .
ruff check .

# Type checking
mypy variant/
```

### Architecture

Variant follows clean architecture principles with separation of concerns:

- **Plugin Layer**: MkDocs plugin for metadata injection (does NOT handle deployment)
- **CLI Layer**: Typer-based commands for build/deploy/publish workflows
- **Models**: Strongly typed Pydantic models for Product and Version
- **Future Layers**: Storage providers, source adapters, build engines, API, and web portal

### URL Strategy

Documentation is served under: `/products/{product}/{version}`
With alias support: `/products/{product}/{alias}` (e.g., `/products/payments/latest`)

## License

MIT License - see LICENSE file for details.