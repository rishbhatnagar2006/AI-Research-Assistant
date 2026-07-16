import json
import os

MEMORY_FILE = "memory/user_memory.json"


DEFAULT_MEMORY = {
    "name": "",
    "preferred_language": "",
    "interests": [],
    "favorite_topics": [],
    "uploaded_domains": [],
    "last_project": "",
    "last_document_type": ""
}


def load_memory():

    if not os.path.exists(MEMORY_FILE):

        save_memory(DEFAULT_MEMORY)

        return DEFAULT_MEMORY.copy()

    try:
        with open(
            MEMORY_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    except Exception:

        save_memory(DEFAULT_MEMORY)

        return DEFAULT_MEMORY.copy()


def save_memory(memory):

    with open(
        MEMORY_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            memory,
            file,
            indent=4
        )


def update_memory(key, value):

    memory = load_memory()

    if key not in memory:
        memory[key] = value

    elif isinstance(memory[key], list):

        if value not in memory[key]:
            memory[key].append(value)

    else:
        memory[key] = value

    save_memory(memory)


def clear_memory():

    save_memory(
        DEFAULT_MEMORY.copy()
    )


def get_memory_value(key):

    memory = load_memory()

    return memory.get(
        key,
        None
    )