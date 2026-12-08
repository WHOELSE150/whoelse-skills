# Visual QA and a usable local link

## Capture and compare

Use a real browser. If `agent-browser` is available, load `agent-browser skills get core`, discover installed commands (including viewport/media emulation and full-page screenshots), and use a dedicated session. Another browser tool or manual browser plus screenshots/DevTools works. Record engine, viewport, DPR, theme, scroll/state and motion phase. Wait for the fonts, image decode and the intended state; scroll to trigger lazy assets and in-view examples before relevant captures. For long pages capture the full page for page length, order and spacing, then real-size section crops for detail. Use the equivalent Paper checkpoints, and record any differing gutters or font metrics.

1. Compare at matching CSS width/zoom/phase; normalize only known uniform raster scale. Record original sizes, shifts and any resampling. Check section starts/ends against the whole reference before aligning any individual crop to landmarks; otherwise local alignment can hide page drift. Avoid stretching to force equal heights. For independently sized Paper artboards compare the same content rail and report any intended gutter difference.
2. For every named section, record `section and state | reference crop/coordinates | Paper/browser capture | mismatch and measured delta if applicable | targeted fix | recapture/verdict`. Inspect structure and bounds, art crop and contrast, type family/weight/baseline/wrap, spacing and repeated lanes, fills, rules, radii, and small details. Use overlays/diffs if Pillow or an equivalent is available; edges, text rendering, compression, and timing differences can create noise. Open the actual crops and explain the mismatch; no generic pixel score substitutes for this.
3. Fix the cause, then inspect a new capture and any section that shares the changed styles. Finish with a fresh whole-page check: vertical rhythm, section joins, global alignment, navigation and footer, font/asset resolution, and hidden or clipped content. Keep one whole-page verdict plus section verdicts; label unresolved items instead of averaging them away.
4. At the reference viewport and supported laptop/tablet/phone widths or requested breakpoints, check for horizontal overflow, legibility, wrapping, stacking, image bounds and clipped controls. Verify real interaction as applicable: navigation/anchors, menu keyboard and Escape behavior, dialogs/focus return, entrance/hover, in-view playback and loop boundaries, pause/resume, and reduced motion on load and on change. Try the static renderer fallback when used. Check console errors and failed requests, including fonts, CSS, JS, runtime imports and lazy assets. Static integrity checks (section order, JS syntax, local asset paths) back up browser evidence without replacing it.

## Serve and hand off

Use the existing project's verified dev command when applicable. For standalone static files, run from the dedicated preview directory (only files intended to be served), choose a free port, and bind to loopback. Example with Python 3:

```sh
python -m http.server 4173 --bind 127.0.0.1
```

Use `python3` or `py -3` instead where that's the installed interpreter. With that binding, use `http://127.0.0.1:4173/`. Use a persistent dev-server facility if available. If a shell timeout or job lifetime kills the server, check server logs, listener, port ownership and served directory. When the intended port is occupied by another service, choose a free port rather than stopping it. Launch outside the timed command lifetime using an available process manager, PowerShell `Start-Process`, or POSIX `nohup` with stdin detached and output redirected. A supervisor may still stop descendants; verify on the actual host.

On Windows, for example, set `$root` to the preview directory, `$port` to the chosen free port, and `$outLog`/`$errLog` to new log paths outside the served directory. Then run:

```powershell
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
$server = Start-Process -FilePath $python -ArgumentList @('-m', 'http.server', "$port", '--bind', '127.0.0.1') `
  -WorkingDirectory $root -WindowStyle Hidden -RedirectStandardOutput $outLog -RedirectStandardError $errLog -PassThru
$server.Id
```

After the launch command exits, make fresh requests from another shell or browser accessible to the intended viewer. Confirm a known page title or unique DOM marker, status and content of the expected CSS, JS, fonts and artwork, and the design-system route if delivered. Check that asset requests serve the actual files; watch for redirects, HTML fallbacks or a wrong app with status 200. Where a static server returns a generic MIME type, verify the bytes and that the browser loads and uses the resource. Open or reload the exact URL in a browser. Record the URL, root, command, PID or service handle when available, and check evidence. Stop a process only when it's yours to stop and you have confirmed its identity.

On a remote host loopback is local to that host; verify that the user can reach the link through an authorized preview/forward or give the runnable project and local command instead. If no long-lived process is supported, report the limitation and the last verified state. No public bind or deployment is needed for a local handoff. See [Python's `http.server` documentation](https://docs.python.org/3/library/http.server.html) for bind and directory behavior.
