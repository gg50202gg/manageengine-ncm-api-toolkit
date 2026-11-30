---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

幫我寫一個 Python 腳本，把 NCM 裡所有 managed 設備匯出成 CSV（至少要 hostname、IP、型號/series），我們大概有 1500 台。NCM 網址是 https://ncm.corp.local:8060，用的是自簽憑證。
