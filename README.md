# CS 555 Final Project — Breaking and Fixing WPA3

**The cryptography behind the Wi-Fi 6 → Wi-Fi 7 upgrade.**
Team: Eli Dubizh and Riley Noggle · Purdue CS 555 (Cryptography), Fall 2026

- **Deliverables:** a 20–25 min presentation (+5 min Q&A) and a 6-page report (excluding references).
- **Abstract:** [`abstract.md`](./abstract.md) · **Assignment:** [`CS555 Final Project.pdf`](./CS555%20Final%20Project.pdf)
- **Presentation date:** _TBD_ · **Report due:** _TBD_

## The talk

| Part | Presenter | What it covers |
|---|---|---|
| Opening | — | A new Wi-Fi number means faster, and Wi-Fi 7 also made stronger security required. |
| Half 1: How Wi-Fi works | Riley | Radio, bands, connecting, generations, and security as a separate track. |
| Half 2: The security Wi-Fi 6 → 7 added | Eli | SAE, Dragonblood (the break), H2E (the fix), beacon protection, multi-link keys. |
| Closing | — | Built, broken, fixed. Correct math can still leak through the code. |

Full flow, timing and Q&A prep: [`outline.md`](./outline.md).

## Repo map

```
outline.md              the talk: sections, timing, Q&A
part1-how-wifi-works/   Half 1 notes (Wi-Fi primer, up to Wi-Fi 6)
part2-wifi7-security/   Half 2 notes, one file per topic, with sources and "to verify" items
slides/half2/           Half 2 slide images + the script that renders them
report/report.md        6-page report draft (same sections as the talk)
tasks/todo.md           what's left
```

## Status

| Piece | Status |
|---|---|
| Abstract | Submitted |
| Notes (both halves) | Written |
| Half 2 slides | Done (`slides/half2/`) |
| Half 1 slides | Riley |
| Report | Next: skeleton only |

## Why Wi-Fi 6 → 7 (and not 7 → 8)

Wi-Fi 8 (802.11bn) is still a draft (ratification ~2028) and defines **no new cryptography**.
The 6 → 7 jump is where security got real changes: WPA3, PMF and beacon protection go from
optional to **mandatory**, H2E is required, and multi-link operation brings a new key hierarchy.
