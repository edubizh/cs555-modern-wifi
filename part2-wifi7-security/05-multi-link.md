# 5. Multi-Link — Several Bands, One Set of Keys

**One-liner:** several bands share one set of keys.

## Applied
- **Multi-Link Operation (MLO)** is Wi-Fi 7's headline feature: one device (a *Multi-Link Device*,
  MLD) uses several bands at once (e.g. 5 GHz + 6 GHz) to be faster and steadier.
- Security question: do you run a separate handshake per band, or one for all? Wi-Fi 7 uses **one
  security association** for the whole multi-link connection.
- This is the one genuinely **new** cryptographic design in Wi-Fi 7.

## The crypto
- **One pairwise key (PTK)** for all links, derived using the *MLD* MAC addresses (not the
  per-band radio addresses).
- **Group keys stay per link:** GTK / IGTK / BIGTK are separate for each band.
- **Background:** each data frame is encrypted with the key plus a **packet number (PN)** that
  goes up by 1 every frame. The same key + PN must **never** be used twice: the two frames would
  be scrambled identically (an attacker can compare them to learn the contents), and with GCM the
  attacker can also forge tags. (More in [`cut/gcmp-256.md`](./cut/gcmp-256.md).)
- **The hazard:** one AES key now encrypts traffic on several links. If two links ever used the
  same packet number with the same key, that's **nonce reuse**. So the CCMP/GCMP nonce was
  redefined around the MLD address, with shared PN handling across links.
- No peer-reviewed break of MLO exists yet. Known issues are design subtleties (nonce reuse) and
  implementation parser bugs (hostapd CVEs).
- **Class ties:** key hierarchies, nonce-based encryption, why one key ↔ one nonce space.

## Riley's notes
- Multi-link key hierarchy (listed under SAE)

## To verify
- [ ] Normative MLO nonce / per-TID replay rules against the ratified 802.11be text.
- [ ] The specific hostapd MLO CVEs, if we cite any.

## Sources
- Wi-Fi 7 MLO security explained: https://safeguard.sh/resources/blog/wi-fi-7-mlo-security-explained-multi-link-operation-wpa3-and-mld-addresses
- IEEE 802.11be-2024: https://en.wikipedia.org/wiki/IEEE_802.11be-2024
- Arista, Security Enhancements in Wi-Fi 7: https://www.arista.com/assets/data/pdf/Whitepapers/Arista-Security-Enhancements-in-Wi-Fi-7.pdf
