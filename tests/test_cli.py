"""Tests for the Variant CLI."""

from typer.testing import CliRunner

from variant.cli import app

runner = CliRunner()


class TestVariantCLI:
    """Test suite for CLI commands."""

    def test_cli_help(self) -> None:
        """Test that CLI shows help when run without arguments."""
        result = runner.invoke(app, [])
        # exit_code 2 is normal for "no_args_is_help=True" with no args
        assert result.exit_code == 2
        assert "variant" in result.output.lower()
        assert "build" in result.output
        assert "deploy" in result.output
        assert "publish" in result.output

    def test_build_command(self) -> None:
        """Test build command invocation."""
        result = runner.invoke(
            app, ["build", "--product", "payments", "--version", "2.0"]
        )
        assert result.exit_code == 0
        assert "Building documentation for payments@2.0" in result.output

    def test_deploy_command(self) -> None:
        """Test deploy command invocation."""
        result = runner.invoke(
            app, ["deploy", "--product", "payments", "--version", "2.0"]
        )
        assert result.exit_code == 0
        assert "Deploying payments@2.0" in result.output

    def test_publish_command(self) -> None:
        """Test publish command invocation."""
        result = runner.invoke(
            app, ["publish", "--product", "payments", "--version", "2.0", "--alias", "latest"]
        )
        assert result.exit_code == 0
        assert "Publishing payments@2.0 as latest" in result.output

    def test_register_command(self) -> None:
        """Test register command invocation."""
        result = runner.invoke(
            app, ["register", "--product", "payments", "--version", "2.0"]
        )
        assert result.exit_code == 0
        assert "Registering payments@2.0" in result.output

    def test_products_list_command(self) -> None:
        """Test products --list command."""
        result = runner.invoke(app, ["products", "--list"])
        assert result.exit_code == 0
        assert "Listing all products" in result.output

    def test_versions_list_command(self) -> None:
        """Test versions --list command."""
        result = runner.invoke(app, ["versions", "--product", "payments", "--list"])
        assert result.exit_code == 0
        assert "Listing versions for payments" in result.output