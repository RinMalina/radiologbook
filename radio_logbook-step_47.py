# === Stage 47: Подсказки команд ===
# Project: RadioLogbook
from difflib import SequenceMatcher


def suggest_command_correction(candidate, known_commands):
    """Return the best matching known command for a mistyped candidate.

    Uses difflib.SequenceMatcher to rank known commands by similarity to
    the candidate and returns the closest match, or None if nothing is close
    enough to be a helpful suggestion.

    Args:
        candidate: The possibly mistyped command string the user entered.
        known_commands: An iterable of valid command strings.

    Returns:
        The most similar known command string, or None if the best match is
        below the similarity threshold.
    """
    if not candidate:
        return None

    best_match = None
    best_ratio = 0.0

    for known in known_commands:
        ratio = SequenceMatcher(None, candidate, known).ratio()
        if ratio > best_ratio:
            best_ratio = ratio
            best_match = known

    if best_match is not None and best_ratio >= 0.8:
        return best_match

    return None


def suggest_correspondent_correction(candidate, known_callsigns):
    """Suggest a corrected callsign from a list of known callsigns.

    Args:
        candidate: The possibly mistyped callsign string.
        known_callsigns: An iterable of valid callsign strings.

    Returns:
        The most similar known callsign, or None if the best match is below
        the similarity threshold.
    """
    if not candidate:
        return None

    best_match = None
    best_ratio = 0.0

    for known in known_callsigns:
        ratio = SequenceMatcher(None, candidate, known).ratio()
        if ratio > best_ratio:
            best_ratio = ratio
            best_match = known

    if best_match is not None and best_ratio >= 0.9:
        return best_match

    return None


def get_command_hint(candidate, known_commands):
    """Return a user-friendly hint for a mistyped command.

    Args:
        candidate: The possibly mistyped command string.
        known_commands: An iterable of valid command strings.

    Returns:
        A short hint string like "Did you mean: add_link?" or None if no
        suggestion is available.
    """
    suggestion = suggest_command_correction(candidate, known_commands)
    if suggestion is not None:
        return f"Did you mean: {suggestion}?"

    return None


if __name__ == "__main__":
    known = ["add_link", "show_log", "delete_entry", "import_file"]
    print(get_command_hint("adlink", known))
    print(get_command_hint("showlog", known))
    print(get_command_hint("delet_entry", known))
    print(get_command_hint("unknown_cmd", known))
