# 1. SAE — Join Without Sending Your Password

**One-liner:** join without sending your password (Diffie–Hellman plus the password).

## Applied
- **The WPA2 problem:** WPA2-Personal derives keys straight from the password. Anyone who records
  one 4-way handshake can guess passwords **offline** as fast as their GPU allows. There's also no
  forward secrecy: learn the password later and you can decrypt old recorded traffic.
- **The WPA3 fix:** SAE (*Simultaneous Authentication of Equals*) replaces the PSK step. Each
  connection runs a fresh password-authenticated key exchange, so:
  - a recorded handshake is useless for offline guessing; each guess needs a live attempt;
  - **forward secrecy**: the session key doesn't depend only on the password.
- After SAE, the normal 4-way handshake still runs, now seeded by the SAE result (the PMK).

## The crypto
- **PAKE:** a password-authenticated key exchange. SAE is *balanced*, meaning both sides know the
  password. It is the Dragonfly handshake (RFC 7664).
- **Groups:** elliptic curves (mandatory group 19 = NIST P-256) or MODP (finite-field) groups.
- **Step 0, password → group element.** Both sides deterministically map the password (plus both
  MAC addresses) to a secret point **PWE** (Password Element). *How* to do this is the whole story
  of [`02`](./02-dragonblood.md) (the leak) and [`03`](./03-h2e.md) (the fix).
- **Commit.** Each side picks random `rand`, `mask` and sends:
  - `scalar = (rand + mask) mod r`
  - `Element = −(mask · PWE)`
- **Shared secret.** Each side computes
  `K = rand · (scalar_peer · PWE + Element_peer)`
  `  = rand · (rand_peer + mask_peer − mask_peer) · PWE = rand · rand_peer · PWE`.
  This is Diffie–Hellman with the password-derived PWE as the generator.
- **Confirm.** Each side sends an HMAC over the transcript, keyed from K. This proves both
  ended up with the same K, i.e. used the same password.
- **Why offline guessing fails:** the transcript (scalars, elements) depends on random values the
  attacker never sees, so testing a password guess needs a live run of the protocol.
- **Class ties:** Diffie–Hellman / CDH, elliptic-curve groups, HMAC as a PRF, forward secrecy.

## Wi-Fi 7 change: SAE with group-dependent hash
- Wi-Fi 7 uses **SAE-EXT-KEY** (AKM suite 24, "SAE using group-dependent hash"): the hash in the
  key derivation matches the group's strength (e.g. SHA-256 for P-256, SHA-384 for P-384,
  SHA-512 for P-521) instead of always SHA-256.
- This is what Riley's notes call "SAE-GDH".

## Riley's notes
- SAE -> SAE-GDH
- Dragonfly PAKE
- Elliptic-curve cryptography
- Group-dependent hashing
- H2E (→ see `03`)
- Multi-link key hierarchy (→ see `05`)

## To verify
- [x] AKM 24 / SAE-EXT-KEY is required for Wi-Fi 7 WPA3-Personal (Meraki and Aruba guides). Exact group → hash mapping still unchecked.
- [ ] Exact IEEE 802.11-2020/2024 clause numbers for the SAE KDF (the standard is paywalled).
- [ ] Sign convention for `Element` (RFC 7664 calls it the inverse of `mask · PWE`).

## Sources
- RFC 7664, Dragonfly Key Exchange: https://www.rfc-editor.org/rfc/rfc7664.html
- SAE overview: https://en.wikipedia.org/wiki/Simultaneous_Authentication_of_Equals
- Dragonblood paper, Section 2 (clear SAE background): https://papers.mathyvanhoef.com/dragonblood.pdf
