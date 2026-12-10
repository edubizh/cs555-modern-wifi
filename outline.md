# Presentation Outline

20–25 min talk + 5 min Q&A. The report follows the same sections.
**Owners:** _TBD — decide who presents each half._

## Opening (~2 min)
A new Wi-Fi number means faster, and Wi-Fi 7 also made stronger security required.
- Hook: "When you type your Wi-Fi password, it never actually travels over the air."
- Roadmap: first how Wi-Fi works, then the security Wi-Fi 7 added.

## Half 1 — How Wi-Fi works (~10 min) · owner: _TBD_
Notes: [`part1-how-wifi-works/`](./part1-how-wifi-works/)

1. **What Wi-Fi is:** devices talking by radio using shared rules (IEEE 802.11).
2. **Bands and channels:** 2.4, 5 and 6 GHz trade range against speed.
3. **Connecting:** your device finds the router, joins, and gets keys.
4. **Each generation:** a new number means faster, and better when crowded.
5. **Security is separate:** WPA → WPA2 → WPA3 is its own track.

## Half 2 — Our niche: the security Wi-Fi 6 → 7 added (~10 min) · owner: _TBD_
Notes: [`part2-wifi7-security/`](./part2-wifi7-security/)

1. **SAE:** join without sending your password (Diffie–Hellman plus the password). → [`01-sae.md`](./part2-wifi7-security/01-sae.md)
2. **Dragonblood:** SAE's math was secure, but its code leaked the password through timing. → [`02-dragonblood.md`](./part2-wifi7-security/02-dragonblood.md)
3. **H2E:** replace the search with a formula, so every password takes the same steps. → [`03-h2e.md`](./part2-wifi7-security/03-h2e.md)
4. **Beacon protection:** nobody can fake being your router. → [`04-beacon-protection.md`](./part2-wifi7-security/04-beacon-protection.md)
5. **Multi-link:** several bands share one set of keys. → [`05-multi-link.md`](./part2-wifi7-security/05-multi-link.md)

## Closing (~2 min)
Built, broken, fixed. Correct math can still leak through the code.
- Recap the arc: how Wi-Fi improves → the security Wi-Fi 7 requires → how it broke → how it was fixed.
- Takeaway: constant-time, formally verified implementations matter as much as the math.

## Q&A (5 min)
Questions we should expect (prep answers in the topic files):
- Why can't an attacker guess the password offline in SAE but can in WPA2?
- What encrypts the data after SAE? (CCMP / GCMP-256: backup in `part2-wifi7-security/cut/gcmp-256.md`.)
- Can a fake AP just accept any password? (No: in SAE's Confirm, the phone checks the AP's proof too.)
- Does beacon protection stop an evil-twin AP before you join? (No, see `04`.)
