#!/usr/bin/env python3
"""
Interview Prep Assistant - Phase A
CLI-based interview practice with LangChain and Ollama.
"""

import sys
import os
import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from datetime import datetime

from langchain_community.chat_models import ChatOllama
from langchain.memory import ConversationSummaryMemory

from config.settings import settings
from core.session_manager import SessionManager
from agents.general_technical_agent import GeneralTechnicalAgent
from models.session import SessionModel

console = Console()
session_manager = SessionManager()


def setup_langsmith():
    """Configure LangSmith if enabled."""
    if settings.is_langsmith_enabled():
        os.environ["LANGCHAIN_TRACING_V2"] = "true"
        os.environ["LANGCHAIN_API_KEY"] = settings.langchain_api_key
        os.environ["LANGCHAIN_PROJECT"] = settings.langchain_project
        console.print("[dim]✅ LangSmith tracing enabled[/dim]")
    else:
        console.print("[dim]ℹ️  LangSmith tracing disabled (optional)[/dim]")


def display_welcome():
    """Display welcome message."""
    console.print(Panel(
        "[bold cyan]Interview Prep Assistant[/bold cyan]\n"
        "[dim]Phase A: Text-Only Foundation[/dim]\n\n"
        "Practice technical interviews with AI-powered questions.\n"
        "Answer 5 questions and get instant practice!",
        border_style="cyan"
    ))


def display_menu():
    """Display main menu and get user choice."""
    console.print("\n[bold]Main Menu[/bold]")
    console.print("[1] Start New Interview (General Technical)")
    console.print("[2] Load Previous Session")
    console.print("[3] Exit")

    choice = Prompt.ask(
        "\nSelect an option",
        choices=["1", "2", "3"],
        default="1"
    )
    return choice


def run_interview():
    """Run a new interview session."""
    console.print("\n[bold cyan]Starting New Interview...[/bold cyan]\n")

    try:
        # Initialize LLM and memory
        console.print("🔧 Initializing AI system...")
        llm = ChatOllama(model=settings.ollama_model, temperature=0.7)
        memory = ConversationSummaryMemory(llm=llm, max_token_limit=2000)

        # Create agent
        agent = GeneralTechnicalAgent(llm, memory)
        console.print("✅ General Technical Agent ready\n")

        # Create session
        session = session_manager.create_session(agent_type="general_technical")
        console.print(f"[dim]Session ID: {session.session_id}[/dim]\n")

        # Run 5 questions
        total_questions = 5

        for i in range(1, total_questions + 1):
            console.print(f"[bold blue]Question {i}/{total_questions}[/bold blue]")

            # Generate question
            try:
                with console.status(f"[cyan]Generating question {i}..."):
                    question = agent.generate_question(i)

                console.print(f"\n[yellow]{question}[/yellow]\n")

            except Exception as e:
                console.print(f"[red]Error generating question: {e}[/red]")
                console.print("[yellow]Skipping this question...[/yellow]\n")
                continue

            # Get user answer
            console.print("[dim]Type your answer below (press Enter when done):[/dim]")
            answer = Prompt.ask("[green]Your answer")

            if not answer.strip():
                console.print("[yellow]Empty answer, skipping...[/yellow]\n")
                continue

            # Save to session (auto-save after each answer)
            session.add_conversation(question, answer)
            session_manager.save_session(session)

            # Update memory
            agent.save_interaction(question, answer)

            console.print("[dim]✅ Answer saved[/dim]\n")

        # Mark session as completed
        session.mark_completed()

        # Save memory summary
        session.memory_summary = agent.get_memory_summary()
        session_manager.save_session(session)

        # Display completion message
        console.print(Panel(
            f"[bold green]✅ Interview Complete![/bold green]\n\n"
            f"Session ID: [cyan]{session.session_id}[/cyan]\n"
            f"Questions answered: [cyan]{session.get_conversation_count()}[/cyan]\n"
            f"Status: [green]{session.status}[/green]\n\n"
            f"Session saved to: [dim]data/sessions/{session.session_id}.json[/dim]",
            border_style="green",
            title="Success"
        ))

    except KeyboardInterrupt:
        console.print("\n\n[yellow]Interview cancelled by user.[/yellow]")
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")
        console.print("[yellow]Please check that Ollama is running and try again.[/yellow]")


def view_sessions():
    """View and load previous sessions."""
    console.print("\n[bold cyan]Previous Sessions[/bold cyan]\n")

    sessions = session_manager.list_sessions()

    if not sessions:
        console.print("[yellow]No previous sessions found.[/yellow]")
        console.print("[dim]Complete an interview to create your first session![/dim]\n")
        return

    # Display sessions table
    table = Table(title="Available Sessions")
    table.add_column("#", style="cyan", width=4)
    table.add_column("Session ID", style="magenta")
    table.add_column("Date", style="green")
    table.add_column("Questions", style="yellow")
    table.add_column("Status", style="blue")

    for idx, (session_id, session) in enumerate(sessions, 1):
        # Parse date
        try:
            dt = datetime.fromisoformat(session.created_at)
            date_str = dt.strftime("%Y-%m-%d %H:%M")
        except:
            date_str = session.created_at[:16]

        table.add_row(
            str(idx),
            session_id,
            date_str,
            str(session.get_conversation_count()),
            session.status
        )

    console.print(table)

    # Ask if user wants to view a session
    if not Confirm.ask("\nView a session?", default=False):
        return

    # Get session number
    choice = Prompt.ask(
        "Enter session number",
        choices=[str(i) for i in range(1, len(sessions) + 1)]
    )

    session_id, session = sessions[int(choice) - 1]
    display_session_details(session)


def display_session_details(session: SessionModel):
    """Display detailed view of a session."""
    console.print("\n" + "=" * 80)
    console.print(f"[bold cyan]Session: {session.session_id}[/bold cyan]")
    console.print("=" * 80 + "\n")

    # Session metadata
    console.print(f"[bold]Created:[/bold] {session.created_at}")
    console.print(f"[bold]Agent:[/bold] {session.agent_type}")
    console.print(f"[bold]Status:[/bold] {session.status}")
    console.print(f"[bold]Questions:[/bold] {session.get_conversation_count()}\n")

    # Memory summary
    if session.memory_summary:
        console.print(Panel(
            session.memory_summary,
            title="Conversation Summary",
            border_style="cyan"
        ))
        console.print()

    # Conversation history
    console.print("[bold]Conversation History:[/bold]\n")

    for conv in session.conversations:
        console.print(f"[bold blue]Q{conv.question_number}:[/bold blue] {conv.question}")
        console.print(f"[bold green]A{conv.question_number}:[/bold green] {conv.user_answer}")
        console.print(f"[dim]{conv.timestamp}[/dim]\n")

    console.print("=" * 80 + "\n")


@click.command()
def main():
    """Interview Prep Assistant - Practice technical interviews with AI."""
    try:
        # Setup LangSmith if configured
        setup_langsmith()

        # Display welcome
        display_welcome()

        # Main loop
        while True:
            choice = display_menu()

            if choice == "1":
                run_interview()
            elif choice == "2":
                view_sessions()
            elif choice == "3":
                console.print("\n[cyan]Thank you for using Interview Prep Assistant![/cyan]")
                console.print("[dim]Keep practicing to improve your skills! 🚀[/dim]\n")
                break

    except KeyboardInterrupt:
        console.print("\n\n[yellow]Exiting...[/yellow]\n")
        sys.exit(0)
    except Exception as e:
        console.print(f"\n[bold red]Unexpected error:[/bold red] {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
