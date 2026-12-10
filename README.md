# CS 555 Final Project — Breaking and Fixing WPA3

**The cryptography behind the Wi-Fi 6 → Wi-Fi 7 upgrade.**
Team: Eli Dubizh and Riley Noggle · Purdue CS 555 (Cryptography), Fall 2026

- **Deliverables:** a 20–25 min presentation (+5 min Q&A) and a 6-page report (excluding references).
- **Abstract:** [`abstract.md`](./abstract.md) (due Oct 30).
- **Assignment:** [`CS555 Final Project.pdf`](./CS555%20Final%20Project.pdf).
- **Presentation date:** _TBD — fill in._ · **Report due:** _TBD — fill in._

---

## The talk in one screen

The full flow, with timing and who presents what, is in [`outline.md`](./outline.md).

| Part | What it covers | Notes live in |
|---|---|---|
| **Opening** | A new Wi-Fi number means faster, and Wi-Fi 7 also made stronger security required. | [`outline.md`](./outline.md) |
| **Half 1 — How Wi-Fi works** | Radio, bands, connecting, generations, and security as a separate track. | [`part1-how-wifi-works/`](./part1-how-wifi-works/) |
| **Half 2 — Wi-Fi 6 → 7 security** | SAE, Dragonblood (the break), H2E (the fix), beacon protection, multi-link keys, each with its crypto math. | [`part2-wifi7-security/`](./part2-wifi7-security/) |
| **Closing** | Built, broken, fixed. Correct math can still leak through the code. | [`outline.md`](./outline.md) |

## Repo map

```
README.md                    ← you are here: overview + status
outline.md                   ← the talk: sections, one-liners, timing, owners
abstract.md                  ← submitted abstract
CS555 Final Project.pdf      ← assignment
part1-how-wifi-works/        ← Half 1 notes (Wi-Fi primer, up to Wi-Fi 6)
part2-wifi7-security/        ← Half 2 notes, one file per topic
report/report.md             ← 6-page report draft (same sections as the talk)
tasks/todo.md                ← what's left, checkable
```

**How we work:** learn and write each topic in its notes file first. The report and the slides
are then built from those notes, so all three stay in sync.

## Status

| Piece | Status |
|---|---|
| Abstract | Done |
| Half 1 notes (primer) | Done; needs trimming into ~10 min of slides |
| Half 2 notes | Outlined (Riley's research + our earlier notes); explanations not written |
| Report | Skeleton only |
| Slides | Not started |

See [`tasks/todo.md`](./tasks/todo.md) for the full checklist.

## Why Wi-Fi 6 → 7 (and not 7 → 8)

Wi-Fi 8 (802.11bn) is still a draft (ratification ~2028) and defines **no new cryptography**.
The 6 → 7 jump is where security got real changes: WPA3, PMF and beacon protection go from
optional to **mandatory**, H2E is required, and multi-link operation brings a new key hierarchy.
