# CS 555 Final Project — The Wi-Fi 6 → 7 Upgrade, Through a Cryptography Lens

Research notes for choosing our CS 555 final project. We started out wanting to
compare **Wi-Fi 7 → Wi-Fi 8**, but after digging in we're pivoting to
**Wi-Fi 6 → Wi-Fi 7**, because that jump is where the *actual, analyzable
cryptography* lives. This doc records what we learned and the path forward.

- **Deliverable:** 20–25 min presentation (+5 min Q&A) and a 6-page report (excl. references).
- **Due:** abstract + team info to `hsxiao@purdue.edu` by **Oct 30**.
- **Assignment:** see [`CS555 Final Project.pdf`](./CS555%20Final%20Project.pdf) — 16 suggested topics.
- **New to Wi-Fi?** Start with our primer: [`intro-to-wifi/`](./intro-to-wifi/) — a friendly, illustrated intro that builds from the basics up to Wi-Fi 6.

---

## TL;DR — the decision

- **Topic:** the cryptography of the Wi-Fi 6 → Wi-Fi 7 upgrade, centered on **WPA3**.
- **Proposed core:** the **SAE / Dragonfly password-authenticated key exchange (PAKE)**,
  the **Dragonblood** side-channel + downgrade attacks on it, and the
  **constant-time Hash-to-Element (H2E)** fix. This is a textbook grad-crypto object:
  a real PAKE, a real break, a principled fix.
- **Why not 7 → 8:** Wi-Fi 8 (802.11bn) is still a draft (ratification ~2028) and defines
  **no new cryptography yet**. There is little to analyze. Details below.

---

## How Wi-Fi "generations" relate to security

A thing that surprised us: **wireless security is a separate track from the Wi-Fi
generation.** The IEEE 802.11 amendments (ax / be / bn) define the PHY/MAC (speed,
bands, latency). Security comes from the Wi-Fi Alliance's WPA program layered on the
802.11i / RSN baseline — so "Wi-Fi 7 security" really means "which WPA3 features Wi-Fi 7
*mandates*," not a brand-new crypto stack.

| Generation | IEEE amendment | Status | Security baseline |
|---|---|---|---|
| Wi-Fi 6 / 6E | 802.11ax (802.11ax-2021) | Released; certified Sept 2019 | WPA3 optional on 6/5/2.4 GHz; **mandatory on 6 GHz (6E)** |
| Wi-Fi 7 | 802.11be-2024 | Released; **certified Jan 8, 2024** | **WPA3 + PMF mandatory**; beacon protection mandatory |
| Wi-Fi 8 | 802.11bn (UHR) | Draft 1.4 (Mar 2026); ratification **~2028** | No new crypto defined; expected to carry WPA3 forward |

WPA3 became **mandatory for all newly Wi-Fi CERTIFIED devices on July 1, 2020**, so it is
already the baseline across Wi-Fi 6E/7 regardless of generation.

---

## Why 6 → 7 beats 7 → 8 (with evidence)

**Wi-Fi 8 is cryptographically thin right now.** 802.11bn's whole point is *reliability and
latency*, not speed or security — it reuses Wi-Fi 7's ~23 Gbps PHY and targets ~25% better
throughput/latency/loss via multi-AP coordination. As of late 2026 the draft defines **no new
mandatory ciphers and no new handshake**; the core technical docs have no security section.
Dedicated privacy work (identifier/metadata randomization) is happening in a *separate*
amendment, **802.11bi**, not in 802.11bn. A "7 → 8 crypto comparison" would mostly be us
writing "…and the crypto is unchanged."

**Wi-Fi 6 → 7 has concrete, gradable crypto:**
- WPA3 + Protected Management Frames go from *optional* (Wi-Fi 6, except 6 GHz) to
  **mandatory** for Wi-Fi 7.
- **Beacon protection** (a WPA3 mechanism, BIGTK + MIC) becomes mandatory.
- **Multi-Link Operation (MLO)** introduces a genuinely new key hierarchy (see below) — the
  one real new cryptographic design in the generation.
- There's a rich, well-documented attack/defense literature (Dragonblood → H2E → Dragondoom
  → Dragonstar) we can go deep on.

---

## The cryptography we can actually dig into

**1. SAE / Dragonfly PAKE (WPA3-Personal).** SAE ("Simultaneous Authentication of Equals") is
a *balanced* PAKE — the concrete instantiation of the Dragonfly handshake (RFC 7664). Both
peers deterministically map the shared password to a secret group element (the Password
Element / PWE) over an EC or MODP group (mandatory group 19 = NIST P-256), then run a
**commit/confirm** Diffie-Hellman exchange. The resulting PMK is *independent of the password*,
giving **forward secrecy and offline-dictionary resistance** that the WPA2-PSK 4-way handshake
never had. (WPA3 still runs the 4-way handshake afterward, now seeded by the SAE PMK.)

**2. The hash-to-group problem.** The original PWE derivation, *"hunting and pecking,"* loops
until it finds a valid curve point — a **variable, password-dependent** number of iterations.
That non-constant-time behavior is the seed of the whole attack story. The fix, **Hash-to-Element
(H2E / SAE-PT)**, is a constant-time map using **Simplified SWU** (RFC 9380). H2E is negotiated
via status code 126 and is **mandatory for 6 GHz and all of Wi-Fi 7**.

**3. Cipher suites & the 192-bit mode.** Baseline is **AES-CCMP-128** (CCM = AES-CTR + CBC-MAC).
WPA3 also allows **AES-GCMP-256** (GCM = AES-CTR + GHASH/GMAC). WPA3-Enterprise's optional
**192-bit mode** pins a CNSA-aligned suite: **GCMP-256, HMAC-SHA-384, ECDHE/ECDSA over P-384,
BIP-GMAC-256** — a clean "why *these* primitives" case study.

**4. Supporting mechanisms.** **PMF (802.11w) is mandatory** across WPA3. **OWE** ("Enhanced
Open," RFC 8110) gives unauthenticated encryption on open networks via ephemeral DH.

**5. The attacks (the fun part).**
- **Dragonblood** (Vanhoef & Ronen, 2019; IEEE S&P 2020): timing **and** cache side channels in
  hunting-and-pecking → **password-partitioning / offline dictionary** attacks; a
  **WPA3-transition-mode downgrade** to WPA2; an SAE **group-downgrade**; and a cheap
  **DoS** bypassing the anti-clogging defense. CVEs: **CVE-2019-9494** (SAE side-channel),
  **CVE-2019-9496** (SAE DoS); **CVE-2019-9495** and **-9497/-9498/-9499** cover the related
  **EAP-pwd** flaws. The fix was H2E.
- **Dragondoom / Dragonstar** (de Almeida Braga et al., EuroS&P 2023): cache side channels
  **persist even in the new SSWU-based SAE-PT path** — and the proposed durable fix,
  **Dragonstar**, rebuilds SAE on the **formally verified HACL\*** library for
  secret-independence. Great "attacks keep adapting, so we need verified constant-time code" arc.

**6. MLO key management (the Wi-Fi-7-specific angle).** In Wi-Fi 7 a Multi-Link Device runs
several radio links under **one** security association: a **single PTK** (keyed by the *MLD* MAC
addresses) encrypts traffic on **all** links at once, while GTK/IGTK/BIGTK stay **per-link**.
Because one AES key now spans multiple links sharing a packet-number space, the CCMP/GCMP
**nonce was redefined to use the MLD MAC** to avoid catastrophic **PN/nonce reuse** — the same
AEAD failure mode that breaks AES-GCM. No peer-reviewed protocol break of MLO exists yet; the
known issues are design-subtlety (nonce reuse) and parser bugs (hostapd CVEs).

---

## Proposed project scopes (pick one)

| Scope | What we'd present | Anchor paper(s) | Crypto it exercises |
|---|---|---|---|
| **A — recommended** | Dragonfly/SAE construction + Dragonblood attacks + H2E fix | Vanhoef & Ronen, *Dragonblood*, IEEE S&P 2020 + RFC 7664 | PAKE design, hash-to-curve, constant-time / side channels, downgrade attacks |
| **B — formal flavor** | Why side channels survived H2E, and verified constant-time crypto | de Almeida Braga et al., *Dragondoom/Dragonstar*, EuroS&P 2023 | side-channel leakage models, formally verified implementations (HACL\*) |
| **C — primitive selection** | WPA3-Enterprise 192-bit / CNSA: "why these primitives?" | CNSA suite + 802.11 cipher-suite docs | AEAD (GCM vs CCM), curve/hash choice, suite consistency |
| **D — thinner** | MLO key hierarchy + the shared-PTK nonce-reuse hazard in Wi-Fi 7 | 802.11be MLO security write-ups | AEAD nonce reuse, key hierarchies |

**Our lean:** Scope **A** as the spine, borrowing B's constant-time/verified-crypto angle for
depth. It's a clean "construction → break → fix" narrative that fits 20–25 min + 6 pages and
stays genuinely cryptographic rather than networking-flavored.

---

## Open questions / next steps

- [ ] **Submit abstract + team info to `hsxiao@purdue.edu` (due Oct 30).**
- [ ] Decide: attack-and-fix *survey* (Scopes A+B) vs. a small *original* contribution — e.g. a
  `dudect`/`ctgrind` constant-time check on a `wpa_supplicant` build, or a Tamarin/ProVerif
  model of the SAE commit/confirm.
- [ ] Pin exact IEEE 802.11-2020/2024 clause numbers for the SAE KDF / PWE derivation (standard
  is paywalled; secondary sources used so far).
- [ ] Confirm the exact CVE IDs assigned to the 2023 Dragondoom findings (MITRE/OSV).
- [ ] Verify the normative MLO nonce / per-TID replay rules against the ratified 802.11be text
  before relying on Scope D.

---

## Sources

**Standards & specs**
- RFC 7664 — Dragonfly Key Exchange: https://www.rfc-editor.org/rfc/rfc7664.html
- RFC 9380 — Hashing to Elliptic Curves (SSWU, used by H2E): https://www.rfc-editor.org/rfc/rfc9380.html
- RFC 8110 — Opportunistic Wireless Encryption (OWE): https://datatracker.ietf.org/doc/html/rfc8110
- IEEE 802.11be-2024 (Wi-Fi 7): https://en.wikipedia.org/wiki/IEEE_802.11be-2024
- IEEE 802.11bn (Wi-Fi 8 / UHR): https://en.wikipedia.org/wiki/IEEE_802.11bn
- SAE overview: https://en.wikipedia.org/wiki/Simultaneous_Authentication_of_Equals

**Attacks & defenses**
- Dragonblood (project page): https://wpa3.mathyvanhoef.com/
- Dragonblood paper: https://papers.mathyvanhoef.com/dragonblood.pdf
- Dragonblood ePrint 2019/383: https://eprint.iacr.org/2019/383
- Dragondoom/Dragonstar (EuroS&P 2023): https://ddealmei.github.io/assets/pdf/papers/2023-eurosp-dragondoom.pdf
- CERT VU#871675 (WPA3 design/impl issues, CVE list): https://www.kb.cert.org/vuls/id/871675

**WPA3 / Wi-Fi 7 / MLO background**
- Wi-Fi Alliance introduces Wi-Fi CERTIFIED 7: https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-introduces-wi-fi-certified-7
- WPA3 mandatory since Jul 1 2020: https://www.cps.bureauveritas.com/newsroom/wi-fi-alliance-announces-wpa3-certification-will-become-mandatory-jul-1st-2020
- Wi-Fi 7 MLO security explained: https://safeguard.sh/resources/blog/wi-fi-7-mlo-security-explained-multi-link-operation-wpa3-and-mld-addresses
- Arista — security enhancements in Wi-Fi 7: https://www.arista.com/assets/data/pdf/Whitepapers/Arista-Security-Enhancements-in-Wi-Fi-7.pdf
- CNSA Suite: https://en.wikipedia.org/wiki/Commercial_National_Security_Algorithm_Suite
- Qualcomm — Wi-Fi 8 / UHR: https://www.qualcomm.com/news/onq/2025/07/wi-fi-8-advancing-wireless-through-ultra-high-reliability
