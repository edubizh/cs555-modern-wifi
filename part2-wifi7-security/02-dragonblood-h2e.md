# 2. Dragonblood → H2E — Built, Broken, Fixed

**One-liner:** timing leaked the password, and constant-time code fixed it.

## Applied
- **2019, Dragonblood** (Vanhoef & Ronen, IEEE S&P 2020): researchers recovered information about
  WPA3 passwords by watching *how long* the handshake took and *which memory* it touched.
- **The fix, H2E (Hash-to-Element):** a new way to compute the password element that takes the same
  time for every password. Wi-Fi 7 (and all 6 GHz networks) **require** it.
- **The sequel, 2023, Dragondoom:** even the fixed code leaked through cache side channels in real
  implementations. The proposed durable fix, **Dragonstar**, builds SAE on formally verified
  constant-time crypto (HACL\*).

## The crypto
### The original method: "hunting and pecking"
```
for counter = 1, 2, 3, ...:
    x = Hash(password, MACs, counter)
    if x is a valid x-coordinate on the curve:
        PWE = (x, y); stop
```
- About half of all `x` values are valid, so the number of loop iterations **depends on the
  password**. Different passwords take different times.
- The original mitigation was to always run a fixed number of iterations (k = 40). But the
  work done *inside* each iteration still leaked.

### The Dragonblood attacks
- **Timing side channel** (MODP groups): the iteration count leaks through response time.
- **Cache side channel** (ECC): an attacker on the same machine sees which code branches ran.
- **Password partitioning:** each leaked observation rules out a slice of the dictionary. With
  enough observations an attacker narrows it to one password, **offline**, cancelling SAE's
  main promise.
- **Downgrade attacks:** WPA3-transition mode can be forced back to WPA2; an attacker can also
  force a weaker SAE group.
- **DoS:** cheap commit floods bypass the anti-clogging defense.
- CVEs: **CVE-2019-9494** (SAE side channel), **CVE-2019-9496** (SAE DoS);
  CVE-2019-9495/-9497/-9498/-9499 cover the related EAP-pwd flaws.

### The fix: H2E
- Map the password to a curve point with **Simplified SWU** (RFC 9380, hashing to elliptic
  curves): a fixed formula with **no loop and no password-dependent branch**.
- Two-step design: a password token **PT** is derived once from the password and SSID; the
  per-connection PWE is then derived from PT and the MAC addresses.
- Negotiated in the SAE commit with status code **126** (SAE_HASH_TO_ELEMENT).
- **Class ties:** hash functions, random oracles / hashing into a group, side channels, and
  why "secure on paper" ≠ "secure in code".

### Dragondoom / Dragonstar (2023)
- de Almeida Braga et al., EuroS&P 2023: cache leaks persisted in real implementations, including
  in the new SSWU-based path.
- Dragonstar: rebuild SAE on **HACL\***, a formally verified library, so secret-independent
  timing is *proven* rather than hoped for.

## Riley's notes
- (H2E listed under SAE; Dragonblood not yet covered.)

## To verify
- [ ] CVE IDs for the 2023 Dragondoom findings (MITRE / OSV).
- [ ] Whether H2E's PT derivation uses SSID + password exactly as described (check RFC 9380
  usage in the Wi-Fi spec / hostapd).
- [ ] Wording of the k = 40 mitigation in RFC 7664.

## Sources
- Dragonblood project page: https://wpa3.mathyvanhoef.com/
- Dragonblood paper: https://papers.mathyvanhoef.com/dragonblood.pdf (ePrint 2019/383)
- RFC 9380, Hashing to Elliptic Curves: https://www.rfc-editor.org/rfc/rfc9380.html
- Dragondoom/Dragonstar (EuroS&P 2023): https://ddealmei.github.io/assets/pdf/papers/2023-eurosp-dragondoom.pdf
- CERT VU#871675: https://www.kb.cert.org/vuls/id/871675
