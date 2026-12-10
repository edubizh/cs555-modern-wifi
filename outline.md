# Presentation Outline

20–25 min talk + 5 min Q&A. The report covers the same material in 8 sections.

## Opening (~2 min)
A new Wi-Fi number means faster, and Wi-Fi 7 also made stronger security required.
- Hook: "When you type your Wi-Fi password, it never actually travels over the air."
- Roadmap: first how Wi-Fi works, then the security Wi-Fi 7 added.

## Half 1: How Wi-Fi works (~10 min) · Riley
Notes: [`part1-how-wifi-works/`](./part1-how-wifi-works/)

1. **What Wi-Fi is:** devices talking by radio using shared rules (IEEE 802.11).
2. **Bands and channels:** 2.4, 5 and 6 GHz trade range against speed.
3. **Connecting:** your device finds the router, joins, and gets keys.
4. **Each generation:** a new number means faster, and better when crowded.
5. **Security is separate:** WPA → WPA2 → WPA3 is its own track.

## Half 2: The security Wi-Fi 6 → 7 added (~10 min) · Eli
Notes: [`part2-wifi7-security/`](./part2-wifi7-security/) · Slides: [`slides/half2/`](./slides/half2/)

| # | Slide | Key points | Image |
|---|---|---|---|
| 1 | SAE (~2.5 min) | Password never goes over the air; each side sends a "mix" and both reach the same number; the starting point comes from the password | `1-sae.png` |
| 2 | Dragonblood (~2.5 min) | Different passwords took different times; fake a new device per clue and cross out guesses offline; the code leaked, not the math | `2-dragonblood.png` |
| 3 | H2E (~2 min) | A formula replaces trial and error; required in Wi-Fi 7; some real code still leaked in 2023 | `3-h2e.png` |
| 4 | Beacon protection (~1.5 min) | Broadcasts used to be fakeable; now each carries a tag joined devices check; only protects devices that joined | `4-beacon-protection.png` |
| 5 | Multi-link (~1.5 min) | Several bands share one traffic key; packet numbers must never repeat; no known break | `5-multi-link.png` |

## Closing (~2 min)
Built, broken, fixed. Correct math can still leak through the code.

## Q&A prep (5 min)
- **Why can't SAE be guessed offline when WPA2 can?** The key depends on random secrets that never leave the devices, so a recorded handshake gives nothing to check guesses against.
- **Can a fake router just accept any password?** No. In SAE's Confirm step, the phone checks the router's proof too.
- **Does beacon protection stop a fake AP before you join?** No. You only get the beacon key after joining.
- **What encrypts the data after joining?** AES-based CCMP, or GCMP-256 in Wi-Fi 7. We left it out to focus on SAE.
