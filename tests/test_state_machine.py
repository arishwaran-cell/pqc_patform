import pytest
from agents.state import MigrationState, assert_transition


def test_valid_transition_is_allowed() -> None:
    assert_transition(MigrationState.DISCOVERED, MigrationState.CLASSIFIED)


def test_invalid_transition_is_rejected() -> None:
    with pytest.raises(ValueError, match="invalid migration transition"):
        assert_transition(MigrationState.DISCOVERED, MigrationState.APPROVED)
