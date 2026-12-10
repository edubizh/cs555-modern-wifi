# Breaking and Fixing WPA3: The Cryptography Behind the Wi-Fi 6 to 7 Upgrade

Eli Dubizh and Riley Noggle · CS 555, Purdue University, Fall 2026

> **Draft.** 6 pages max, excluding references. Sections mirror [`../outline.md`](../outline.md);
> write each section from its notes file. Page budgets are targets.
> Final format (LaTeX / Google Doc / Word): _TBD — check the course requirements._

## Abstract
_Adapt from [`../abstract.md`](../abstract.md), shortened to ~150 words._

## 1. Introduction (~0.5 page)
_Wi-Fi generations improve speed; Wi-Fi 7 also made WPA3 mandatory. Our question: what
cryptography came with that, how was it broken, and how was it fixed? Contributions and roadmap._

## 2. Background: How Wi-Fi Works (~0.75 page)
_From [`../part1-how-wifi-works/`](../part1-how-wifi-works/). Keep only what Section 3 needs:_
- 2.1 Wi-Fi, 802.11, access points and clients
- 2.2 Connecting: scan → authenticate → associate → 4-way handshake
- 2.3 Generations at a glance (one table, up to Wi-Fi 7)
- 2.4 Security as a separate track (WPA → WPA2 → WPA3)

## 3. The Security Wi-Fi 6 → 7 Added (~3.75 pages)
_Lead with the "what Wi-Fi 7 mandates" table from
[`../part2-wifi7-security/README.md`](../part2-wifi7-security/README.md)._

### 3.1 SAE: A Password-Authenticated Key Exchange (~1 page)
_From `01-sae.md`. WPA2's offline-dictionary problem → Dragonfly commit/confirm → why offline
guessing fails → SAE-EXT-KEY in Wi-Fi 7._

### 3.2 Dragonblood: How SAE Leaked the Password (~1 page)
_From `02-dragonblood.md`. Hunting and pecking → timing/cache side channels → password
partitioning → downgrade, weaker-curve and DoS attacks._

### 3.3 Hash-to-Element: Fixing the Leak (~0.75 page)
_From `03-h2e.md`. The 40-iteration patch and why it failed → SSWU-based H2E (constant time,
required in Wi-Fi 7) → Dragondoom/Dragonstar and formally verified code._

### 3.4 Beacon Protection (~0.5 page)
_From `04-beacon-protection.md`. Beacon spoofing → BIGTK + BIP MIC → replay counter → limits._

### 3.5 Multi-Link Key Management (~0.5 page)
_From `05-multi-link.md`. One PTK across links, per-link group keys, the nonce-reuse hazard._

## 4. Discussion (~0.5 page)
_Lessons: secure on paper vs. secure in code; constant-time and formally verified
implementations; downgrade risk during transition; what Wi-Fi 8 does (not) change._

## 5. Conclusion (~0.25 page)
_Built, broken, fixed._

## References
_Collect from the Sources section of each notes file. Use one citation style throughout._
