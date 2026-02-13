"""CLI tool for searching, filtering, and testing public APIs."""

import click
from rich.console import Console
from rich.table import Table

from .catalog import all_apis, categories as get_categories, get, meta, search
from .client import test_call

console = Console()


@click.group()
def cli():
    """api-vault: Search, filter, and test 1,400+ public APIs."""
    pass


@cli.command()
@click.argument("query")
@click.option("--category", "-c", default=None, help="Filter by category")
@click.option("--auth", "-a", default=None, help="Filter by auth type (No, apiKey, OAuth)")
@click.option("--limit", "-n", default=20, help="Max results to show")
def search_cmd(query, category, auth, limit):
    """Search APIs by name or description."""
    results = search(query, category=category, auth=auth)
    if not results:
        console.print("[yellow]No APIs found.[/yellow]")
        return

    table = Table(title=f"Search: '{query}' ({len(results)} results)")
    table.add_column("Name", style="cyan", no_wrap=True)
    table.add_column("Description")
    table.add_column("Auth", style="green")
    table.add_column("Category", style="magenta")

    for api in results[:limit]:
        table.add_row(api.name, api.description, api.auth, api.category)

    console.print(table)
    if len(results) > limit:
        console.print(f"[dim]...and {len(results) - limit} more. Use --limit to see more.[/dim]")


@cli.command("list")
@click.option("--category", "-c", default=None, help="Filter by category")
@click.option("--auth", "-a", default=None, help="Filter by auth type")
@click.option("--limit", "-n", default=30, help="Max results")
def list_cmd(category, auth, limit):
    """List all APIs, optionally filtered."""
    results = search("", category=category, auth=auth)
    if not results:
        console.print("[yellow]No APIs found.[/yellow]")
        return

    table = Table(title=f"APIs ({len(results)} total)")
    table.add_column("Name", style="cyan", no_wrap=True)
    table.add_column("Description")
    table.add_column("Auth", style="green")
    table.add_column("HTTPS")
    table.add_column("Category", style="magenta")

    for api in results[:limit]:
        table.add_row(api.name, api.description, api.auth, "Yes" if api.https else "No", api.category)

    console.print(table)
    if len(results) > limit:
        console.print(f"[dim]...and {len(results) - limit} more. Use --limit to see more.[/dim]")


@cli.command()
def categories():
    """List all API categories."""
    cats = get_categories()
    m = meta()
    console.print(f"[bold]{m['total']} APIs across {len(cats)} categories[/bold]\n")
    for cat in cats:
        count = len(search("", category=cat))
        console.print(f"  [cyan]{cat}[/cyan] ({count})")


@cli.command()
@click.argument("name")
def info(name):
    """Show full details for an API by name."""
    api = get(name)
    if not api:
        console.print(f"[red]API '{name}' not found.[/red] Try: api-vault search {name}")
        return

    console.print(f"\n[bold cyan]{api.name}[/bold cyan]")
    console.print(f"  [dim]Category:[/dim]    {api.category}")
    console.print(f"  [dim]Description:[/dim] {api.description}")
    console.print(f"  [dim]Auth:[/dim]        {api.auth}")
    console.print(f"  [dim]HTTPS:[/dim]       {'Yes' if api.https else 'No'}")
    console.print(f"  [dim]CORS:[/dim]        {api.cors}")
    console.print(f"  [dim]URL:[/dim]         {api.url}\n")


@cli.command()
@click.argument("name")
def test(name):
    """Make a test GET request to an API."""
    api = get(name)
    if not api:
        console.print(f"[red]API '{name}' not found.[/red]")
        return

    console.print(f"[dim]Testing {api.name} at {api.url}...[/dim]")
    result = test_call(api.url)

    # Sanitize body for Windows console encoding
    def _safe(text):
        return text.encode("ascii", errors="replace").decode("ascii") if text else ""

    if result["ok"]:
        console.print(f"[green]Status: {result['status_code']}[/green]")
        console.print(f"[dim]Content-Type: {result['content_type']}[/dim]")
        console.print(f"\n{_safe(result['body_preview'])}")
    elif result.get("error"):
        console.print(f"[red]Error: {result['error']}[/red]")
    else:
        console.print(f"[yellow]Status: {result['status_code']}[/yellow]")
        console.print(f"{_safe(result['body_preview'])}")


# Register search_cmd as "search"
cli.add_command(search_cmd, "search")


def main():
    cli()


if __name__ == "__main__":
    main()
