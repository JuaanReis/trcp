import json
import questionary
from pathlib import Path
from copy import deepcopy
from questionary import Choice
from provider.conf import config

system = config["system"]

ROOT = Path(__file__).resolve().parents[3]
CONFIG_PATH = ROOT / "provider" / "conf" / "config.json"

def config_menu():
    data = deepcopy(config)
    settings = data["system"]

    while True:
        choices = [
            Choice(
                title=f"{key}: {value}",
                value=key,
            )
            for key, value in settings.items()
        ]

        choices.extend([
            Choice("Save and exit", value="save"),
            Choice("Cancel", value="cancel"),
        ])

        selected = questionary.select(
            "Configuration:",
            choices=choices,
        ).ask()

        if selected is None or selected == "cancel":
            return None

        if selected == "save":
            with CONFIG_PATH.open("w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

            config.clear()
            config.update(data)

            return data

        current = settings[selected]

        value = questionary.text(
            f"Edit {selected}:",
            default=str(current),
        ).ask()

        if value is None:
            continue

        try:
            if isinstance(current, bool):
                settings[selected] = value.lower() == "true"

            elif isinstance(current, int):
                settings[selected] = int(value)

            elif isinstance(current, float):
                settings[selected] = float(value)

            else:
                settings[selected] = value

        except ValueError:
            print("\nInvalid value. Try again.\n")