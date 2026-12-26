# Smoke Signal

- For Hush rig development and animation review, require the [360° × 3 inspection](art/hush/orbit/README.md) on every test and delivery route. Before starting a rig rebuild, run the orbit preflight described there. Diagnostic runs and sampled stills cannot pass review.

- Apply the `optimzation` skill for multi-step work. Keep the current chat as the coordination point if the user requests delivery management. Delegate substantial independent work in fresh contexts with short briefs and bounded results.
- When the user changes a requirement during work, reread the active scope before starting another verification or build. Reuse checks that still apply. Verify a small display edit with one focused check. `display.html`, the preview, and receiver changes do not require rebuilding the Windows client.
- Package desktop changes only after source edits and their behavior checks are settled. Use `tools/build-desktop.ps1`, which skips unchanged builds and checks that the staged source still matches the workspace before replacing the executable. Treat a new user request as a reason to reassess the pending build.
- Leave running client and receiver processes alone unless the user asks to start, stop, or restart them. Tell the user when a verified replacement is ready.
- For Hush Blender work and every new or revised Hush animation, follow the [Hush workflow](art/hush/WORKFLOW.md). Run [whole-body checks](art/hush/body_checks/README.md) across every route. The coordinator must run the review checks before requesting approval and again with user approval before production rendering, promotion or release. Stop on rejection or missing evidence. Give blind viewers only the neutral clip and first-impression questions.
