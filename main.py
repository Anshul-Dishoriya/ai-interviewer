#!/usr/bin/env python3
"""
Interview Prep Assistant - Phase B
CLI-based interview practice with LangChain, Ollama, and Voice Input.
"""

import sys
import os
import click
import time
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from datetime import datetime
try:
    from pynput import keyboard
    PYNPUT_AVAILABLE = True
except ImportError:
    PYNPUT_AVAILABLE = False

from langchain_community.chat_models import ChatOllama
from langchain.memory import ConversationSummaryMemory

from config.settings import settings
from core.session_manager import SessionManager
from agents.general_technical_agent import GeneralTechnicalAgent
from models.session import SessionModel
from services.voice import AudioRecorder, WhisperSTT
from utils.langsmith_logger import TranscriptionLogger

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
        "[dim]Phase B: Text + Voice Input[/dim]\n\n"
        "Practice technical interviews with AI-powered questions.\n"
        "Answer 5 questions using text OR voice input!",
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


def get_voice_input(
    session_id: str, question_number: int, whisper_stt: WhisperSTT, transcription_logger: TranscriptionLogger
) -> tuple[str, str, float, str]:
    """
    Record audio and transcribe to text.

    Args:
        session_id: Current session ID
        question_number: Question number for file naming
        whisper_stt: WhisperSTT instance
        transcription_logger: Logger for LangSmith

    Returns:
        Tuple of (transcribed_text, audio_file_path, confidence, langsmith_run_id)
    """
    # Use device 9 (sof-hda-dsp: - (hw:1,7) - 16000Hz native)
    recorder = AudioRecorder(input_device_index=9)
    audio_file_path = Path(f"data/audio/{session_id}_q{question_number}.wav")

    # Start recording
    recorder.start_recording()

    # Use pynput if available, otherwise use simple Enter key
    if PYNPUT_AVAILABLE:
        console.print("\n[bold red]🔴 Recording...[/bold red] [dim]Press SPACE to stop[/dim]")

        # Wait for spacebar press
        stop_recording = [False]

        def on_press(key):
            if key == keyboard.Key.space:
                stop_recording[0] = True
                return False  # Stop listener

        listener = keyboard.Listener(on_press=on_press)
        listener.start()
        listener.join()
    else:
        console.print("\n[bold red]🔴 Recording...[/bold red] [dim]Press ENTER to stop[/dim]")
        input()  # Wait for Enter key

    # Stop recording
    audio_data = recorder.stop_recording()
    recorder.save_to_file(audio_data, audio_file_path)
    recorder.cleanup()

    console.print(f"[dim]⏹️  Recording stopped (captured {len(audio_data):,} bytes)[/dim]")

    # Show file size
    if audio_file_path.exists():
        file_size_kb = audio_file_path.stat().st_size / 1024
        console.print(f"[dim]💾 Saved: {file_size_kb:.1f} KB[/dim]")

    # Transcribe
    console.print("[cyan]⏳ Transcribing...[/cyan]")
    try:
        result = whisper_stt.transcribe_file(audio_file_path)
        transcribed_text = result["text"]
        confidence = result["confidence"]

        # Log to LangSmith
        langsmith_run_id = transcription_logger.log_transcription(
            audio_file_path=str(audio_file_path),
            transcribed_text=transcribed_text,
            confidence=confidence,
            model_name=whisper_stt.model_name,
            session_id=session_id,
        )

        console.print(f"\n[bold green]You said:[/bold green] {transcribed_text}")
        console.print(f"[dim]Confidence: {confidence:.2%}[/dim]\n")

        return transcribed_text, str(audio_file_path), confidence, langsmith_run_id

    except Exception as e:
        console.print(f"[red]Error transcribing audio: {e}[/red]")
        return "", str(audio_file_path), 0.0, None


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
        console.print("✅ General Technical Agent ready")

        # Initialize voice services
        console.print("🎤 Initializing voice services...")
        whisper_stt = WhisperSTT(model_name="base")
        transcription_logger = TranscriptionLogger()
        console.print("✅ Voice services ready\n")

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

            # Get user answer - choose input mode
            console.print("\n[bold]How would you like to answer?[/bold]")
            console.print("[T] Type answer  [V] Speak answer")
            input_mode_choice = Prompt.ask(
                "Select input mode",
                choices=["t", "T", "v", "V"],
                default="T"
            ).upper()

            answer = ""
            audio_file_path = None
            transcription_confidence = None
            langsmith_transcription_run_id = None

            if input_mode_choice == "T":
                # Text input
                console.print("\n[dim]Type your answer below (press Enter when done):[/dim]")
                answer = Prompt.ask("[green]Your answer")
                input_mode = "text"
            else:
                # Voice input
                answer, audio_file_path, transcription_confidence, langsmith_transcription_run_id = (
                    get_voice_input(session.session_id, i, whisper_stt, transcription_logger)
                )
                input_mode = "voice"

                # Ask for confirmation
                if answer:
                    is_correct = Confirm.ask("Is this correct?", default=True)
                    if not is_correct:
                        console.print("[yellow]Let's try again...[/yellow]")
                        answer, audio_file_path, transcription_confidence, langsmith_transcription_run_id = (
                            get_voice_input(session.session_id, i, whisper_stt, transcription_logger)
                        )

            if not answer.strip():
                console.print("[yellow]Empty answer, skipping...[/yellow]\n")
                continue

            # Save to session (auto-save after each answer)
            session.add_conversation(
                question=question,
                answer=answer,
                audio_file_path=audio_file_path,
                input_mode=input_mode,
                transcription_confidence=transcription_confidence,
                langsmith_transcription_run_id=langsmith_transcription_run_id,
            )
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

        # Show input mode and voice details
        mode_icon = "🎤" if conv.input_mode == "voice" else "⌨️"
        console.print(f"[dim]{mode_icon} Input mode: {conv.input_mode}[/dim]")

        if conv.input_mode == "voice" and conv.audio_file_path:
            console.print(f"[dim]🔊 Audio: {conv.audio_file_path}[/dim]")
            if conv.transcription_confidence:
                console.print(f"[dim]✓ Confidence: {conv.transcription_confidence:.2%}[/dim]")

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
