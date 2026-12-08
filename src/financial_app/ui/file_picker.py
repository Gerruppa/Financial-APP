"""The Windows "choose a folder" and "choose a file" dialogs, for the imports. Only the native window has them: a
browser never tells a page the path of a chosen file, so there the path is typed."""

from collections.abc import Callable
from pathlib import Path

import webview
from nicegui import app, ui

from financial_app.ui.file_delivery import downloads_dir, is_native


async def _pick(kind: webview.FileDialog, file_types: tuple[str, ...], last: str) -> str | None:
    """The path chosen, or None when cancelled; the dialog starts beside the ``last`` one, else in Pobrane."""
    window = app.native.main_window
    assert window is not None  # the buttons are drawn only in the native window
    start = Path(last.strip()).parent if last.strip() else downloads_dir()
    chosen = await window.create_file_dialog(kind, directory=str(start), file_types=file_types)
    return chosen[0] if chosen else None


def pick_buttons(prefix: str, on_picked: Callable[[str], None], file_types: tuple[str, ...], last: str = "") -> None:
    """Draw "Wybierz folder" and "Wybierz plik" (``<prefix>-pick-folder``, ``<prefix>-pick-file``), which hand the
    chosen path to ``on_picked``; nothing in a browser."""
    if not is_native():
        return

    async def pick(kind: webview.FileDialog, types: tuple[str, ...]) -> None:
        path = await _pick(kind, types, last)
        if path is not None:
            on_picked(path)

    with ui.row().classes("gap-2"):
        ui.button("Wybierz folder", icon="folder_open", on_click=lambda: pick(webview.FileDialog.FOLDER, ())).props(
            "no-caps"
        ).mark(f"{prefix}-pick-folder")
        ui.button("Wybierz plik", icon="description", on_click=lambda: pick(webview.FileDialog.OPEN, file_types)).props(
            "outline no-caps"
        ).mark(f"{prefix}-pick-file")
    ui.label("albo wklej ścieżkę:").classes("text-sm k-muted")
