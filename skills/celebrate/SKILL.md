---
name: celebrate
description: Trigger Hush's celebration dance in Smoke Signal when the user asks for it or invokes Celebrate directly.
---

# Celebrate

When the user asks to make Hush dance or invokes this skill, run the bundled script once on the Windows workstation running Smoke Signal. Resolve `scripts/send-celebrate.ps1` to an absolute path from this installed skill's directory, then invoke it with PowerShell.

```powershell
powershell.exe -NoProfile -NonInteractive -ExecutionPolicy RemoteSigned -File "<absolute path to send-celebrate.ps1>"
```

Report success only when the script exits successfully. Otherwise relay its error and stop. Use the script as the sole interface for the dance. It handles the workstation's local adapter credentials without exposing them.
