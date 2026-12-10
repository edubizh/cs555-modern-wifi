# CCMP-128 → GCMP-256 — Encrypting Your Data

> **Cut from the talk and report (decided 2026-12-10).** Its slot went to a second
> Dragonblood/H2E section. Kept as **Q&A backup**, e.g. "what encrypts the data after SAE?".
> Mostly Riley's research.

**One-liner:** stronger, faster encryption that also catches tampering.

## Applied
- After joining, every data frame is encrypted *and* authenticated.
- **Before:** CCMP-128 (AES-CCM, 128-bit key), the WPA2/WPA3 baseline.
- **Wi-Fi 7:** adds support for **GCMP-256** (AES-GCM, 256-bit key).
- Why switch: GCM is **faster** (parallelizable, hardware-accelerated) and the 256-bit key gives a
  bigger margin. Neither cipher has a practical attack today ("no practical attacks known", not
  "unbreakable").
- Both give: confidentiality, an **authentication tag** (rejects modified frames), and
  **replay protection** (rejects resent old frames).

## The crypto
- **AEAD:** authenticated encryption with associated data. The frame header is authenticated but
  not encrypted; the body is both.
- **CCM = AES-CTR + CBC-MAC.** Two AES passes per block (one to encrypt, one to MAC). Sequential:
  CBC-MAC can't be parallelized.
- **GCM = AES-CTR + GHASH.** One AES pass per block plus a polynomial hash over GF(2^128) keyed by
  `H = AES_k(0)`. Parallelizable, and modern CPUs have instructions for it.
  - The switch is *from CBC-MAC to GHASH*, not away from GHASH.
- **Nonce = packet number (PN) + sender address.** The 48-bit PN goes up by 1 every frame, so a
  nonce never repeats under one key.
- **Replay protection:** the receiver drops any frame whose PN isn't larger than the last one seen.
- **Why nonce reuse is catastrophic in GCM:** the same nonce gives the same keystream (XOR two
  ciphertexts → XOR of plaintexts), *and* it lets an attacker solve for H and forge tags (the
  "forbidden attack"). This is why `05`'s multi-link nonce rules matter.
- **Aside: WPA3-Enterprise 192-bit mode** pins a CNSA suite: GCMP-256, HMAC-SHA-384,
  ECDH/ECDSA over P-384, BIP-GMAC-256.
- **Class ties:** block ciphers / PRPs, CTR mode, MACs, CPA vs CCA security, nonces.

## Riley's notes
1. CCMP-128 -> GCMP-256
- AES-CCM -> AES-GCM
- More secure, but both are unbreakable now
- Why switch from GHASH?
- Faster
- Authentication tags
- Ciphertext modification
- Replay protection
- Use packet number for initial value?
- Performance comparisons

## To verify
- [ ] Wi-Fi 7 certification text: is GCMP-256 *required to support*, and when is it *used*?
- [ ] Exact nonce layout (CCMP includes a priority/flags byte; GCMP nonce = A2 ‖ PN).
- [ ] A citable CCM vs GCM performance comparison (Riley's "performance comparisons").

## Sources
- Arista, Security Enhancements in Wi-Fi 7: https://www.arista.com/assets/data/pdf/Whitepapers/Arista-Security-Enhancements-in-Wi-Fi-7.pdf
- NIST SP 800-38C (CCM) and SP 800-38D (GCM)
- CNSA Suite: https://en.wikipedia.org/wiki/Commercial_National_Security_Algorithm_Suite
