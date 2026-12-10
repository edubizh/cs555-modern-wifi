# 2. Dragonblood — How SAE Leaked the Password

**One-liner:** SAE's math was secure, but its code leaked the password through timing.

## Applied
- **2019, Dragonblood** (Mathy Vanhoef & Eyal Ronen, IEEE S&P 2020): researchers recovered WPA3
  passwords by watching *how long* the handshake took and *which memory* it touched.
- It brought back **offline guessing**, the exact attack SAE was built to stop.
- The fix is [`03-h2e.md`](./03-h2e.md).

## The crypto
### The job: password → point
SAE needs a secret starting point on the curve, the **PWE**, made from the password (see `01`).
Hash the password into a number `x`, then find the curve point with that `x`.
**Catch:** only about half of all `x` values have a point, because only about half of all numbers
are squares in mod math (e.g. mod 7, the only squares are 1, 2 and 4).

### Hunting and pecking (the original method)
```
for counter = 1, 2, 3, ...:
    x = Hash(password, both MAC addresses, counter)
    if x is on the curve:
        PWE = (x, y); stop
```
- Each try is roughly a coin flip, so the number of tries **depends on the password** (and the
  addresses). Each password has its own fixed count.
- More tries means more work, which means the device's Commit reply comes **later**.

### Side channels: the leak
A side-channel attack ignores the messages and watches **how the device behaves**:
- **Timing:** time the gap before the reply, which reveals the number of tries.
- **Cache (memory):** a spy program on the same device sees which memory the loop touches.
- Analogy: a safecracker listening to the clicks, not breaking the lock.

### Password partitioning: clues add up
1. The try count depends on the password **and the MAC addresses**, and anyone can fake a MAC address.
2. The attacker connects many times as **different fake devices**. Each one gives a new try count, a new clue.
3. Offline, test every dictionary password against each clue. Mismatches are thrown away.
4. Each clue splits the dictionary, so a few dozen clues narrow it to one password.

Paper's cost estimate: trying every 8-character lowercase password costs **under $125** in cloud computing.

### Dragonblood's other attacks (it didn't break the math, it attacked everything around it)
| Attack | How | What it abused |
|---|---|---|
| **Downgrade to WPA2** | A fake AP advertises "WPA2 only" on a transition-mode network; record the WPA2 handshake and guess offline | Backward compatibility (the "unlocked back door") |
| **Weaker curve** | Forge "I don't support that group" replies until both sides pick the weakest curve | Unprotected negotiation |
| **Denial of service** | Flood the AP with SAE commits from fake addresses; the expensive hunting and pecking overloads it. Anti-clogging tokens are bypassed because a nearby attacker can read the tokens sent to its fake addresses | Expensive math + a weak defense |

- CVEs: **CVE-2019-9494** (SAE side channel), **CVE-2019-9496** (SAE DoS);
  CVE-2019-9495/-9497/-9498/-9499 cover the related EAP-pwd flaws.
- **Class ties:** hash functions, side channels, why "secure on paper" ≠ "secure in code".

## Riley's notes
- (Dragonblood not yet covered in Riley's outline.)

## To verify
- [ ] The "$125" figure and its exact wording in the Dragonblood paper.
- [ ] Which CVE covers which attack (CERT VU#871675 lists them).
- [ ] Which Dragonblood attacks hit ECC groups vs MODP groups (timing vs cache).

## Sources
- Dragonblood project page: https://wpa3.mathyvanhoef.com/
- Dragonblood paper: https://papers.mathyvanhoef.com/dragonblood.pdf (ePrint 2019/383)
- RFC 7664, Dragonfly Key Exchange: https://www.rfc-editor.org/rfc/rfc7664.html
- CERT VU#871675: https://www.kb.cert.org/vuls/id/871675
