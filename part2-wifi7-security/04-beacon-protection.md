# 4. Beacon Protection — Nobody Can Fake Being Your Router

**One-liner:** nobody can fake being your router.

## Applied
- Routers broadcast a **beacon** about every 100 ms: network name, channel, settings.
- **Before:** beacons had no authentication. Anyone with a radio can send fake ones, e.g. "switch
  to another channel" or wrong power-save info, to disrupt or steer clients.
- **PMF (802.11w)** already protected *unicast* management frames (like deauth), and it's
  mandatory in WPA3. **Beacon protection** extends that to the broadcast beacons. Optional in
  Wi-Fi 6, **mandatory in Wi-Fi 7**.
- **Limitation:** it only helps clients that already joined and hold the key. It doesn't stop
  an evil-twin AP from fooling someone who hasn't connected yet. (Good Q&A answer.)

## The crypto
- **BIGTK** (Beacon Integrity Group Temporal Key): a group key the AP hands to clients during the
  4-way handshake (and refreshes with the group key handshake).
- **BIP** (Broadcast Integrity Protocol): the AP adds a **MIC** (a MAC tag) to each beacon,
  computed with BIGTK (BIP-CMAC-128, or BIP-GMAC-256 in the stronger suites).
- **Replay protection:** each protected beacon carries an increasing counter (BIPN); clients
  drop anything not newer than the last one.
- It's a MAC and not a signature: every client holding BIGTK *could* forge beacons. The threat
  model is outsiders without the key.
- **Class ties:** MACs (CMAC / GMAC), integrity vs confidentiality, replay counters, symmetric
  vs public-key authentication.

## Live demo idea (Riley)
Spoof beacons against our own test AP, with and without beacon protection.
- Only on our own equipment, in an isolated setup. Transmitting fake beacons on shared
  networks is not OK.
- Backup plan if live fails: pre-recorded video or a Wireshark capture.

## Riley's notes
3. Traditional beacons -> Beacon Protection
- Beacon spoofing (quick live example?)
- BIGTK
- BIP and MIC
- Replay protection

## To verify
- [ ] Which BIP variants Wi-Fi 7 allows/requires.
- [ ] Demo feasibility: hardware/driver support for beacon protection on our test AP and client.

## Sources
- Arista, Security Enhancements in Wi-Fi 7: https://www.arista.com/assets/data/pdf/Whitepapers/Arista-Security-Enhancements-in-Wi-Fi-7.pdf
- Wi-Fi Alliance, Wi-Fi CERTIFIED 7: https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-introduces-wi-fi-certified-7
- Vanhoef et al., "Protecting Wi-Fi Beacons from Outsider Forgeries" (WiSec 2020): background on beacon protection's design
