"""Install the bundled Celebrate skill into the shared user library."""

import json
from pathlib import Path
import stat
from tempfile import TemporaryDirectory


SKILL_FILES = (Path("SKILL.md"), Path("scripts") / "send-celebrate.ps1")
SETTINGS_FILE = "settings.json"
COLLISION = ("A different or edited Celebrate skill already exists in your shared skills library. "
             "Move that folder to keep it, then try again.")


class CelebrateInstallError(Exception):
    """An installer error safe to show in the desktop app."""


def _settings_bytes(token_file, adapter_port):
    settings = {"token_file": str(token_file), "adapter_port": adapter_port}
    return (json.dumps(settings, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def _is_local_entry(path, kind):
    metadata = path.lstat()
    return (kind(metadata.st_mode)
            and not (getattr(metadata, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT))


def _read_installed_settings(destination, resources):
    scripts = destination / "scripts"
    if (not _is_local_entry(destination, stat.S_ISDIR)
            or {entry.name for entry in destination.iterdir()} != {"SKILL.md", "scripts", SETTINGS_FILE}
            or not _is_local_entry(scripts, stat.S_ISDIR)
            or {entry.name for entry in scripts.iterdir()} != {"send-celebrate.ps1"}):
        raise CelebrateInstallError(COLLISION)

    for relative_path, expected in resources.items():
        path = destination / relative_path
        if not _is_local_entry(path, stat.S_ISREG):
            raise CelebrateInstallError(COLLISION)
        with path.open("rb") as stream:
            if stream.read(len(expected) + 1) != expected:
                raise CelebrateInstallError(COLLISION)

    config = destination / SETTINGS_FILE
    if not _is_local_entry(config, stat.S_ISREG):
        raise CelebrateInstallError(COLLISION)
    with config.open("rb") as stream:
        data = stream.read(65537)
    try:
        value = json.loads(data)
        token_file = value["token_file"]
        adapter_port = value["adapter_port"]
        if (isinstance(token_file, str) and Path(token_file).is_absolute()
                and type(adapter_port) is int and 1 <= adapter_port <= 65535
                and data == _settings_bytes(token_file, adapter_port)):
            return data
    except (KeyError, RecursionError, TypeError, ValueError):
        pass
    raise CelebrateInstallError(COLLISION)


def install_celebrate_skill(token_file: Path, adapter_port: int) -> str:
    source = Path(__file__).resolve().parent / "skills" / "celebrate"
    try:
        resources = {path: (source / path).read_bytes() for path in SKILL_FILES}
    except OSError:
        raise CelebrateInstallError("The bundled Celebrate skill is unavailable. Reinstall Smoke Signal and try again.") from None

    settings = _settings_bytes(token_file.absolute(), adapter_port)
    library = Path.home() / ".agents" / "skills"
    destination = library / "celebrate"
    try:
        library.mkdir(parents=True, exist_ok=True)
        try:
            destination.lstat()
        except FileNotFoundError:
            with TemporaryDirectory(prefix=".celebrate-", dir=library) as temp:
                staged = Path(temp) / "celebrate"
                (staged / "scripts").mkdir(parents=True)
                for path, data in resources.items():
                    (staged / path).write_bytes(data)
                (staged / SETTINGS_FILE).write_bytes(settings)
                try:
                    staged.rename(destination)
                    return "installed"
                except OSError:
                    # A second installer may have published its complete skill first.
                    if not destination.exists() and not destination.is_symlink():
                        raise

        if _read_installed_settings(destination, resources) == settings:
            return "up-to-date"
        with TemporaryDirectory(prefix=".celebrate-", dir=library) as temp:
            staged_config = Path(temp) / SETTINGS_FILE
            staged_config.write_bytes(settings)
            staged_config.replace(destination / SETTINGS_FILE)
        return "updated"
    except OSError:
        raise CelebrateInstallError("Could not write to your shared skills library. Check folder access and try again.") from None
