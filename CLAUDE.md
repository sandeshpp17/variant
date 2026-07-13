# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Variant is a multi-product and multi-version documentation platform for MkDocs. It enables organizations to manage documentation for multiple products, repositories, and versions from a single portal.

## Development Commands

### Environment Setup
- Python 3.12+ required
- Uses `pyproject.toml` for project configuration
- Uses Ruff for linting/formatting
- Uses pytest for testing

### Common Commands
```bash
# Install dependencies
pip install -e .

# Run tests
pytest

# Run a single test
pytest tests/test_specific.py::test_function_name

# Format and lint
ruff format .
ruff check .

# Build the project
variant build
```

## Architecture

### Module Structure
- `plugin/` - MkDocs plugin that enriches builds with metadata (does NOT deploy, clone repos, or manage Git)
- `cli/` - Typer-based deployment CLI (variant build, deploy, publish, register, products, versions)
- `metadata/` - Metadata registry for storing product/version information
- `storage/` - Storage providers (FilesystemStorage, future: MinIO, S3, etc.)
- `source/` - Source providers (LocalSource, GitSource, future: GitHub, GitLab, etc.)
- `builder/` - Build adapters (MkDocsBuilder, future: Docusaurus, Sphinx)
- `deployment/` - Deployment engine that prepares builds, calls builders, uploads artifacts
- `models/` - Strongly typed models for Product and Version
- `api/` - Future REST/GraphQL API
- `portal/` - Future web portal

### Key Design Principles
- Follow SOLID principles and Clean Architecture
- Plugin-based architecture with loose coupling
- Prefer composition over inheritance
- Everything replaceable through interfaces
- MkDocs plugin only enriches builds; deployment belongs in CLI/deployment engine
- URL strategy: `/products/{product}/{version}` with alias support (e.g., `/products/payments/latest`)

### Metadata Models
- **Product**: id, name, description, owner, category
- **Version**: id, title, aliases, release_date, status (draft, preview, alpha, beta, rc, released, deprecated, archived)
- Metadata JSON generated during build and injected into site

### Builder Pattern
Generic `Builder` interface with `build()`, `clean()`, `validate()` methods. `MkDocsBuilder` is the initial implementation.

### Storage Pattern
`StorageProvider` interface with `FilesystemStorage` implementation. Future support for cloud storage providers.

### Source Pattern
`SourceProvider` interface with `LocalSource` and `GitSource` implementations. Designed to support monorepos and multiple repositories.

### Deployment Engine
`DeploymentEngine` orchestrates the build process without depending on MkDocs internals. Handles preparation, building, uploading, metadata updates, and alias publishing.