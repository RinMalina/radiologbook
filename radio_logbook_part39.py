# === Stage 39: Настройки приложения ===
# Project: RadioLogbook
DEFAULT_SETTINGS = {
    "theme": "dark",
    "language": "en",
    "date_format": "%Y-%m-%d",
    "timezone": "UTC",
    "units": {
        "frequency": "MHz",
        "power": "W",
    },
    "notifications": {
        "enabled": False,
        "sound": True,
    },
    "export": {
        "default_format": "json",
        "backup_enabled": True,
    },
    "validation": {
        "min_bandwidth": 1,
        "max_record_length": 5000,
    },
}

VALID_THEMES = ("light", "dark", "system")
VALID_LANGUAGES = ("en", "ru", "de", "fr")
VALID_DATE_FORMATS = ("%Y-%m-%d", "%d.%m.%Y", "%m/%d/%Y")
VALID_UNITS = ("MHz", "kHz", "W", "dBm")
VALID_FORMATS = ("json", "csv", "xml")


class SettingsError(ValueError):
    def __init__(self, key, message):
        self.key = key
        self.message = message
        super().__init__(message)


def _validate(value, valid_values, key, allowed):
    if value not in valid_values:
        raise SettingsError(
            key,
            f"Invalid value {value!r} for setting {key}. Allowed: {', '.join(allowed)}",
        )


def _normalize(value, expected_type):
    if not isinstance(value, expected_type) or isinstance(value, bool):
        raise SettingsError(
            "type",
            f"Setting {value!r} must be of type {expected_type.__name__}",
        )
    return value


def build_settings(raw):
    if raw is None:
        return dict(DEFAULT_SETTINGS)
    if not isinstance(raw, dict):
        raise SettingsError("root", "Settings must be a dictionary")
    raw = dict(raw)

    theme = raw.get("theme", DEFAULT_SETTINGS["theme"])
    _validate(theme, VALID_THEMES, "theme", VALID_THEMES)

    language = raw.get("language", DEFAULT_SETTINGS["language"])
    _validate(language, VALID_LANGUAGES, "language", VALID_LANGUAGES)

    date_format = raw.get("date_format", DEFAULT_SETTINGS["date_format"])
    _validate(date_format, VALID_DATE_FORMATS, "date_format", VALID_DATE_FORMATS)

    units = DEFAULT_SETTINGS["units"]
    for key, value in units.items():
        if key in raw.get("units", {}):
            _validate(raw["units"][key], VALID_UNITS, f"units.{key}", VALID_UNITS)
            units[key] = raw["units"][key]

    export = DEFAULT_SETTINGS["export"]
    default_format = raw.get("export", {}).get("default_format", export["default_format"])
    _validate(default_format, VALID_FORMATS, "export.default_format", VALID_FORMATS)
    export["default_format"] = default_format

    result = {
        "theme": theme,
        "language": language,
        "date_format": date_format,
        "timezone": raw.get("timezone", DEFAULT_SETTINGS["timezone"]),
        "units": units,
        "notifications": {
            "enabled": raw.get("notifications", {}).get("enabled", DEFAULT_SETTINGS["notifications"]["enabled"]),
            "sound": raw.get("notifications", {}).get("sound", DEFAULT_SETTINGS["notifications"]["sound"]),
        },
        "export": export,
        "validation": {
            "min_bandwidth": raw.get("validation", {}).get("min_bandwidth", DEFAULT_SETTINGS["validation"]["min_bandwidth"]),
            "max_record_length": raw.get("validation", {}).get("max_record_length", DEFAULT_SETTINGS["validation"]["max_record_length"]),
        },
    }
    return result


def merge_settings(base, override):
    merged = build_settings(base)
    merged.update(build_settings(override))
    return merged


def get_settings(raw=None):
    return build_settings(raw)


if __name__ == "__main__":
    sample = {
        "theme": "light",
        "language": "ru",
        "date_format": "%d.%m.%Y",
        "units": {"frequency": "kHz", "power": "dBm"},
        "export": {"default_format": "csv"},
    }
    print(get_settings(sample))
    try:
        build_settings({"theme": "neon"})
    except SettingsError as exc:
        print(f"Caught: {exc.key} -> {exc.message}")
