"""
Session manager for saving and loading interview sessions.
Handles JSON persistence of session data.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import List, Optional, Tuple
from models.session import SessionModel


class SessionManager:
    """Manages interview session persistence."""

    def __init__(self, data_dir: Path = None):
        """
        Initialize the session manager.

        Args:
            data_dir: Directory for storing session files (default: data/sessions)
        """
        if data_dir is None:
            data_dir = Path("data/sessions")

        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)

    def create_session(self, agent_type: str = "general_technical") -> SessionModel:
        """
        Create a new interview session.

        Args:
            agent_type: Type of agent for this session

        Returns:
            New SessionModel instance
        """
        timestamp = int(datetime.now().timestamp())
        session_id = f"session_{timestamp}"

        return SessionModel(
            session_id=session_id,
            agent_type=agent_type
        )

    def save_session(self, session: SessionModel) -> Path:
        """
        Save session to JSON file.

        Args:
            session: SessionModel to save

        Returns:
            Path to the saved file
        """
        # Update timestamp
        session.updated_at = datetime.now().isoformat()

        # Create file path
        file_path = self.data_dir / f"{session.session_id}.json"

        # Save to JSON
        with open(file_path, 'w') as f:
            json.dump(session.model_dump(), f, indent=2)

        return file_path

    def load_session(self, session_id: str) -> Optional[SessionModel]:
        """
        Load session from JSON file.

        Args:
            session_id: ID of the session to load

        Returns:
            SessionModel if found and valid, None otherwise
        """
        file_path = self.data_dir / f"{session_id}.json"

        try:
            with open(file_path, 'r') as f:
                data = json.load(f)

            # Validate and create model
            return SessionModel.model_validate(data)

        except FileNotFoundError:
            return None
        except json.JSONDecodeError as e:
            print(f"Warning: Corrupted session file {session_id}: {e}")
            return None
        except Exception as e:
            print(f"Warning: Error loading session {session_id}: {e}")
            return None

    def list_sessions(self) -> List[Tuple[str, SessionModel]]:
        """
        List all available sessions.

        Returns:
            List of tuples (session_id, SessionModel) sorted by creation time (newest first)
        """
        sessions = []

        # Find all JSON files in data directory
        for file_path in self.data_dir.glob("session_*.json"):
            session_id = file_path.stem  # filename without extension
            session = self.load_session(session_id)

            if session is not None:
                sessions.append((session_id, session))

        # Sort by creation time (newest first)
        sessions.sort(key=lambda x: x[1].created_at, reverse=True)

        return sessions

    def delete_session(self, session_id: str) -> bool:
        """
        Delete a session file.

        Args:
            session_id: ID of the session to delete

        Returns:
            True if deleted, False if not found
        """
        file_path = self.data_dir / f"{session_id}.json"

        try:
            file_path.unlink()
            return True
        except FileNotFoundError:
            return False

    def get_session_count(self) -> int:
        """
        Get total number of sessions.

        Returns:
            Number of session files
        """
        return len(list(self.data_dir.glob("session_*.json")))
