# Half 2 — The Security Wi-Fi 6 → 7 Added

One file per topic, in talk order. Each file has the same layout:

- **One-liner:** what we say on the slide.
- **Applied:** what changed and why anyone should care.
- **The crypto:** the math behind it, tied to class topics.
- **Riley's notes:** raw research points, kept as written.
- **To verify:** claims we haven't confirmed yet. Don't put these in the report until they're checked.
- **Sources**

| # | Topic | One-liner |
|---|---|---|
| 1 | [SAE](./01-sae.md) | Join without sending your password. |
| 2 | [Dragonblood](./02-dragonblood.md) | SAE's math was secure, but its code leaked the password through timing. |
| 3 | [H2E](./03-h2e.md) | Replace the search with a formula, so every password takes the same steps. |
| 4 | [Beacon protection](./04-beacon-protection.md) | Nobody can fake being your router. |
| 5 | [Multi-link](./05-multi-link.md) | Several bands share one set of keys. |

Dragonblood → H2E is the core of the project, so it gets **two sections**: the break (`02`) and
the fix (`03`). GCMP-256 was cut on 2026-12-10 to make room (see "Out of scope").

## What Wi-Fi 7 mandates (vs. Wi-Fi 6)

| | Wi-Fi 6 | Wi-Fi 7 |
|---|---|---|
| WPA3 | Optional (mandatory only on 6 GHz / 6E) | **Mandatory** |
| PMF (802.11w) | Optional outside WPA3 | **Mandatory** |
| SAE password element | Hunting-and-pecking allowed | **H2E required** |
| Beacon protection | Optional | **Mandatory** |
| Multi-link key hierarchy | — | **New** |

Note: WPA3 has been mandatory for *all newly certified devices* since July 1, 2020, whatever
the generation. Security is a separate track from the Wi-Fi number; "Wi-Fi 7 security" means
"which WPA3 features Wi-Fi 7 certification requires."

## Out of scope
- **CCMP-128 → GCMP-256** (data encryption): cut from the talk and report. Notes kept in
  [`cut/gcmp-256.md`](./cut/gcmp-256.md) as Q&A backup.
- **OWE / Enhanced Open** (RFC 8110): encryption on open networks. Mention at most in one line.
- **WPA3-Enterprise 192-bit mode:** covered only in `cut/gcmp-256.md`.
- **Wi-Fi 8 (802.11bn):** no new crypto. Privacy work is in a separate amendment, 802.11bi.
