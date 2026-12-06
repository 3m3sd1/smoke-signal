# Smoke Signal

- Apply the `optimzation` skill for multi-step work. Keep the current chat as the coordination point if the user requests delivery management. Delegate substantial independent work in fresh contexts with short briefs and bounded results.
- When the user changes a requirement during work, reread the active scope before starting another verification or build. Reuse checks that still apply. Verify a small display edit with one focused check. `display.html`, the preview, and receiver changes do not require rebuilding the Windows client.
- Package desktop changes only after source edits and their behavior checks are settled. Use `tools/build-desktop.ps1`, which skips unchanged builds and checks that the staged source still matches the workspace before replacing the executable. Treat a new user request as a reason to reassess the pending build.
- Leave running client and receiver processes alone unless the user asks to start, stop, or restart them. Tell the user when a verified replacement is ready.
