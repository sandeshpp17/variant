# Project: Variant - Multi-Product & Multi-Version Documentation Platform for MkDocs

You are an experienced Python architect and MkDocs plugin developer.

Help me build an open-source project called **Variant**.

## Vision

Variant is **not just another MkDocs plugin**.

It is a documentation platform that enables organizations to manage documentation for multiple products, multiple repositories, and multiple versions from a single portal.

Think of it as bringing ideas from Mike, Antora, and Backstage TechDocs into the MkDocs ecosystem, while remaining modular and extensible.

The architecture should be clean, plugin-based, and production-ready.

---

# Design Principles

* Follow SOLID principles.
* Follow Clean Architecture where appropriate.
* Keep components loosely coupled.
* Everything should be replaceable through interfaces.
* Prefer composition over inheritance.
* Write type-safe Python.
* Use Python 3.12+.
* Add comprehensive docstrings.
* Write unit tests for new functionality.
* Use dataclasses or Pydantic where they improve clarity.
* Avoid unnecessary dependencies.
* Use MkDocs' official plugin APIs instead of monkey-patching.

---

# High-Level Architecture

Variant consists of multiple modules.

```
variant/

    plugin/
        MkDocs plugin

    cli/
        Deployment CLI

    metadata/
        Metadata registry

    storage/
        Storage providers

    source/
        Source providers

    builder/
        MkDocs build adapter

    deployment/
        Deployment engine

    models/

    api/
        (future)

    portal/
        (future)
```

The MkDocs plugin should only enrich the build.

Deployment, version management, repository management, and publishing belong in the CLI and deployment engine.

---

# Phase 1 Goals

Build a minimal but extensible foundation.

## MkDocs Plugin

Create a plugin named:

```
variant
```

Configuration example:

```yaml
plugins:
  - variant:
      product:
        id: payments
        name: Payments API

      version:
        id: 2.0
        title: "2.0"

      aliases:
        - latest
        - stable
```

The plugin should:

* validate configuration
* expose metadata during build
* generate metadata JSON
* inject metadata into the generated site
* create extension points for future features

The plugin should NOT:

* deploy documentation
* clone repositories
* upload files
* manage Git
* publish releases

---

# Metadata Model

Create strongly typed models.

Product

```
id
name
description
owner
category
```

Version

```
id
title
aliases
release_date
status
```

Status should support:

```
draft
preview
alpha
beta
rc
released
deprecated
archived
```

---

# Generated Metadata

Generate something similar to:

```json
{
  "product": {
    "id": "payments",
    "name": "Payments API"
  },
  "version": {
    "id": "2.0",
    "title": "2.0",
    "aliases": [
      "latest"
    ]
  }
}
```

Keep the schema extensible.

---

# CLI

Create a Typer-based CLI.

Command namespace:

```
variant
```

Example commands:

```
variant build

variant deploy

variant publish

variant register

variant products

variant versions
```

The CLI should call internal services instead of containing business logic.

---

# Deployment Engine

Create an abstraction.

```
DeploymentEngine
```

Responsibilities:

* prepare build
* call builder
* upload artifacts
* update metadata
* publish aliases

The engine must not depend on MkDocs internals.

---

# Builder Interface

Create a generic builder abstraction.

Example:

```
Builder

build()

clean()

validate()
```

Implement:

```
MkDocsBuilder
```

Future builders could include Docusaurus or Sphinx.

---

# Source Providers

Create an interface.

```
SourceProvider
```

Implementations:

```
LocalSource

GitSource
```

Future:

* GitHub
* GitLab
* Bitbucket
* ZIP
* Object Storage

---

# Storage Providers

Create an interface.

```
StorageProvider
```

Implement:

```
FilesystemStorage
```

Future:

* MinIO
* S3
* Azure Blob
* GCS

---

# Metadata Store

Create an abstraction.

```
MetadataStore
```

Implement:

```
JsonMetadataStore
```

Future:

* SQLite
* PostgreSQL
* REST API

---

# Deployment Configuration

Future configuration should support both local and remote repositories.

Example:

```yaml
product:
  id: payments

source:
  type: local
```

or

```yaml
product:
  id: payments

source:
  type: git
  repository: https://github.com/company/payments-docs.git
  ref: v2.0.0
```

or

```yaml
source:
  type: github
  owner: company
  repo: payments
  ref: release/2.0
```

---

# Repository Support

The platform should eventually support:

* single repository
* monorepo
* multiple repositories
* external repositories

The design should not assume documentation always comes from one Git repository.

---

# URL Strategy

Design around:

```
/products/{product}/{version}
```

Example:

```
/products/payments/latest

/products/payments/2.0

/products/identity/latest
```

Aliases should resolve naturally.

---

# Future Features

Design extension points for:

* search indexing
* lifecycle management
* release channels
* authentication
* RBAC
* audit logs
* REST API
* GraphQL
* webhooks
* plugin ecosystem
* custom deployment hooks

Do not implement these now.

Only prepare interfaces.

---

# Coding Standards

* Use Ruff.
* Use pytest.
* Use pyproject.toml.
* Organize modules cleanly.
* Prefer dependency injection.
* Avoid global state.
* Write meaningful error messages.
* Keep public APIs stable.

---

# Development Workflow

Work incrementally.

For every step:

1. Explain the design briefly.
2. Implement only one feature.
3. Add tests.
4. Update documentation if needed.
5. Wait for approval before moving to the next feature.

Do not generate the whole project at once.

Start by creating the project structure, dependency configuration, and the minimal MkDocs plugin that loads successfully and writes a metadata JSON file during the build.

