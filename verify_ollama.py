#!/usr/bin/env python3
"""
Verify Ollama setup for Interview Prep Assistant.
Checks if Ollama is running, model is available, and LangChain works.
"""

import sys
import subprocess
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def check_ollama_running():
    """Check if Ollama service is running."""
    try:
        result = subprocess.run(
            ["ollama", "list"],
            capture_output=True,
            text=True,
            timeout=5
        )
        return result.returncode == 0
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return False


def check_model_exists(model_name="llama3.2:3b"):
    """Check if specified model is downloaded."""
    try:
        result = subprocess.run(
            ["ollama", "list"],
            capture_output=True,
            text=True,
            timeout=5
        )
        return model_name in result.stdout
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return False


def test_langchain_connection(model_name="llama3.2:3b"):
    """Test if LangChain can connect to Ollama."""
    try:
        from langchain_community.chat_models import ChatOllama
        from langchain.schema import HumanMessage

        llm = ChatOllama(model=model_name, temperature=0.7)
        response = llm.invoke([HumanMessage(content="Say 'Hello'")])
        return True, response.content
    except Exception as e:
        return False, str(e)


def main():
    """Main verification routine."""
    console.print("\n[bold cyan]Interview Prep Assistant - Ollama Verification[/bold cyan]\n")

    # Results table
    table = Table(title="Verification Results")
    table.add_column("Check", style="cyan")
    table.add_column("Status", style="magenta")
    table.add_column("Details", style="green")

    all_passed = True
    model_name = "llama3.2:3b"

    # Check 1: Ollama running
    console.print("🔍 Checking if Ollama is running...")
    ollama_running = check_ollama_running()

    if ollama_running:
        table.add_row("Ollama Service", "✅ PASS", "Ollama is running")
    else:
        table.add_row("Ollama Service", "❌ FAIL", "Ollama not detected")
        all_passed = False

    # Check 2: Model exists
    if ollama_running:
        console.print(f"🔍 Checking if model '{model_name}' is available...")
        model_exists = check_model_exists(model_name)

        if model_exists:
            table.add_row("Model Available", "✅ PASS", f"{model_name} found")
        else:
            table.add_row("Model Available", "❌ FAIL", f"{model_name} not found")
            all_passed = False

    # Check 3: LangChain connection
    if ollama_running and model_exists:
        console.print("🔍 Testing LangChain connection...")
        success, result = test_langchain_connection(model_name)

        if success:
            table.add_row("LangChain Test", "✅ PASS", "Connection successful")
        else:
            table.add_row("LangChain Test", "❌ FAIL", f"Error: {result[:50]}")
            all_passed = False

    # Display results
    console.print(table)
    console.print()

    # Final status and instructions
    if all_passed:
        console.print(Panel(
            "[bold green]✅ All checks passed![/bold green]\n\n"
            "You're ready to start Phase A implementation.\n"
            "Next steps:\n"
            "  1. Create virtual environment: python3 -m venv venv\n"
            "  2. Activate it: source venv/bin/activate\n"
            "  3. Install dependencies: pip install -r requirements.txt",
            title="Success",
            border_style="green"
        ))
        return 0
    else:
        # Provide specific instructions based on what failed
        instructions = []

        if not ollama_running:
            instructions.append(
                "[bold red]❌ Ollama is not running[/bold red]\n\n"
                "Install Ollama:\n"
                "  • Visit: https://ollama.com\n"
                "  • macOS: brew install ollama\n"
                "  • Linux: curl -fsSL https://ollama.com/install.sh | sh\n\n"
                "Start Ollama:\n"
                "  • Run: ollama serve"
            )
        elif not model_exists:
            instructions.append(
                f"[bold yellow]⚠️  Model '{model_name}' not found[/bold yellow]\n\n"
                f"Download the model:\n"
                f"  • Run: ollama pull {model_name}\n\n"
                f"This will download ~2GB. Please wait for it to complete."
            )
        else:
            instructions.append(
                "[bold red]❌ LangChain connection failed[/bold red]\n\n"
                "Try these steps:\n"
                "  1. Ensure Ollama is running: ollama serve\n"
                "  2. Test manually: ollama run llama3.2:3b \"Hello\"\n"
                "  3. Install dependencies: pip install langchain langchain-community\n"
                "  4. Re-run this script: python verify_ollama.py"
            )

        console.print(Panel(
            "\n".join(instructions),
            title="Setup Required",
            border_style="red"
        ))
        return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        console.print("\n\n[yellow]Verification cancelled.[/yellow]")
        sys.exit(1)
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")
        sys.exit(1)
