import os
from aqt import gui_hooks, mw
from aqt.editor import Editor

ADDON_DIR = os.path.dirname(__file__)


def _read_asset(filename: str) -> str:
    path = os.path.join(ADDON_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def ensure_note_type() -> None:
    """Create the ShuffleCloze note type automatically if it doesn't exist yet."""
    if not mw or not mw.col:
        return

    config = mw.addonManager.getConfig(__name__) or {}
    model_name = config.get("note_type_name", "ShuffleCloze")

    models = mw.col.models
    if models.by_name(model_name):
        return

    model = models.new(model_name)

    for field_name in ("Front", "Back", "Count"):
        models.add_field(model, models.new_field(field_name))

    tmpl = models.new_template("ShuffleCloze Card")
    tmpl["qfmt"] = _read_asset("front.html")
    tmpl["afmt"] = _read_asset("back.html")
    models.add_template(model, tmpl)

    model["css"] = _read_asset("style.css")

    models.add(model)


def wrap_shuffle_cloze(editor: Editor) -> None:
    editor.web.eval("wrap('[[L:', ']]');")


def setup_buttons(buttons, editor: Editor):
    config = mw.addonManager.getConfig(__name__) or {}
    label = config.get("button_label", "+Shuffle")
    shortcut = config.get("shortcut", "Ctrl+Shift+L")

    btn = editor.addButton(
        icon=None,
        cmd="shuffle_cloze_wrap",
        func=wrap_shuffle_cloze,
        tip=f"Wrap selected text as [[L:item]] ({shortcut})",
        label=label,
        keys=shortcut,
    )
    buttons.append(btn)
    return buttons


gui_hooks.profile_did_open.append(ensure_note_type)
gui_hooks.editor_did_init_buttons.append(setup_buttons)
