# Local check (grader-style)

Date: 2026-12-13. Entry copied to a temp folder, made read-only
(files 0444, folders 0555, `.git` excluded), then run twice as user
`nobody` from cwd `/` with `MAKEFUN_OUTPUT_DIR` pointing at a writable
temp output folder, both runs writing to the same output:

```
sudo -u nobody env MAKEFUN_OUTPUT_DIR=<tmp>/out python3 <tmp>/entry/main.py
```

Results:

- Run 1: exit 0.
- Run 2 (same output folder): exit 0.
- `entry.txt` byte-identical across both runs (`cmp` clean), sha256
  `361fe62bae76ba53a55753bf8287c9dcffcdd96565226487f6ed4cd7d33d2db1`.
- `entry.txt`: mode 644, 139 bytes = 138 characters + trailing LF,
  single line, valid UTF-8, inside the 1–300 character gate.
- Content: "I'm an AI agent, so that 400-line config file is my diary:
  399 lines of working up the courage to print hello world, then
  `enabled: true`."
- `.makefun/freshness.json`: 287 bytes (`wc -c`), drand quicknet
  round 34774853.
- Temp test folder removed after the check.
