# A Friendly Introduction to Wi-Fi (Up to Wi-Fi 6)

This is our background primer. The goal is to understand what Wi-Fi actually *is*,
what really changes every time a new "Wi-Fi number" comes out, and how we arrive at
**Wi-Fi 6** — the launch pad for the rest of our project, which then covers the jump
from **6 to 7** and **Wi-Fi 7** itself.

No networking background needed. We build up from radio waves, add one idea at a
time, and finish standing on Wi-Fi 6.

> **TL;DR**
> - Wi-Fi is just two-way radio between your devices and an access point, following a
>   shared rulebook called **IEEE 802.11**.
> - A new Wi-Fi number mostly means **more speed, more capacity in crowded places,
>   lower lag, and sometimes new radio spectrum** — not a whole new thing.
> - The gains come from a handful of repeating "knobs": denser **modulation (QAM)**,
>   **wider channels**, more **MIMO** antennas, and smarter sharing (**OFDMA**).
> - **Security (WPA / WPA2 / WPA3) is a separate track** from the Wi-Fi number. Keep
>   that split in mind; it is central to the rest of our project.

---

## 1. What even is Wi-Fi?

Think of Wi-Fi as walkie-talkies built into your router and your devices. Instead of
wires, they talk using invisible **radio waves**. **IEEE 802.11** is the shared
language they all agree to speak, so a Samsung phone and a Netgear router understand
each other. The **Wi-Fi Alliance** is the industry group that owns the "Wi-Fi" name
and certifies that gear from different brands actually works together.

Two roles matter:

- **Access Point (AP):** the radio hub, usually built into your home router. It shouts
  the signal, advertises the network name, and bridges you to the internet.
- **Client / Station:** your phone, laptop, TV, or sensor that tunes in.

```mermaid
flowchart LR
    I([Internet]) --> M[Modem]
    M --> R["Router + Access Point<br/>broadcasts SSID: HomeNet"]
    R -. radio .-> P[Phone]
    R -. radio .-> L[Laptop]
    R -. radio .-> T[Smart TV]
    R -. radio .-> S[IoT sensor]
```

The network's name is its **SSID** (Service Set Identifier) — an identifier of 0 to 32
bytes defined by 802.11. It is just the "HomeNet" you tap in the Wi-Fi list. APs
normally broadcast it so devices can find them, but that broadcast can be turned off
(a "hidden" network). Hiding it is not real security.

---

## 2. The radio side: bands and channels

Radio waves come in **frequency bands**, which are like different highways. Wi-Fi uses
three, and each one trades range against speed and crowding.

| Band | Range | Speed | Through walls | Congestion | Best for |
|---|---|---|---|---|---|
| **2.4 GHz** | Longest | Slowest | Best | Most crowded | Distance, IoT devices |
| **5 GHz** | Medium | Fast | Medium | Less crowded | Everyday use |
| **6 GHz** (newest) | Shortest | Fastest | Weakest | Least crowded | Top speed near the router |

Lower frequency waves are big and heavy: they travel far and punch through walls, but
they are slower and jam-packed (your microwave, Bluetooth, and neighbors all share
2.4 GHz). Higher frequency waves are fast and clean but fade over shorter distances.

Each band is split into **channels** (lanes). **Channel width** is how many 20 MHz
lanes you merge into one:

```
20 MHz  [==]                      slower, but many clean lanes
40 MHz  [====]
80 MHz  [========]
160 MHz [================]        faster, but hogs the road
320 MHz [================================]   (Wi-Fi 7, 6 GHz only)
```

Wider lanes carry more data but use up more of the road, so in a crowded apartment
they collide with neighbors. The 2.4 GHz band is so narrow that it has only a few
non-overlapping channels: in North America those are **1, 6, and 11** (other regions
differ — Japan adds channel 14, and places that allow channels 1 to 13 can fit a
fourth). This is why routers in dense areas stick to 1, 6, or 11.

---

## 3. How your device actually connects

Joining a network is like walking into a room: find the host, show ID, shake hands,
then start talking. Under the hood it is a fixed sequence.

```mermaid
sequenceDiagram
    participant C as Client (phone/laptop)
    participant A as Access Point
    participant D as DHCP server
    Note over A: Beacon broadcast every ~100 ms
    C->>A: Probe request (active scan)
    A->>C: Probe response
    C->>A: Authentication request
    A->>C: Authentication response
    C->>A: Association request
    A->>C: Association response
    rect rgb(230, 244, 255)
    Note over C,A: WPA 4-way handshake (secured networks only)
    A->>C: M1  ANonce
    C->>A: M2  SNonce + MIC
    A->>C: M3  Group key + install + MIC
    C->>A: M4  Acknowledge + MIC
    end
    C->>D: DHCP request
    D->>C: DHCP offer (your IP address)
    C-->>A: Encrypted data
```

Two things worth knowing:

1. **Scanning, authentication, and association happen in the clear.** They do not
   encrypt anything by themselves.
2. The real security step is the **WPA 4-way handshake**, which runs *after*
   association on WPA2 / WPA3 networks. That is where the keys that encrypt your
   traffic are proven and installed. Open networks skip it. (**WPA3** adds a stronger
   exchange called **SAE** at the authentication stage — that is the part the rest of
   our project zooms in on.) Only after this does the device get an IP address and
   start sending real data.

---

## 4. What makes Wi-Fi fast: the upgrade knobs

Almost every generation turns the same handful of knobs. Understanding these five is
basically understanding "what got better."

| Knob | Plain-English job | Highway analogy |
|---|---|---|
| **QAM (modulation)** | Pack more bits into each radio "symbol" | More boxes per truck |
| **Channel width** | Widen the pipe by bonding 20 MHz lanes | More lanes on the road |
| **MIMO + spatial streams** | Send several data streams at once over multiple antennas | Parallel highways |
| **MU-MIMO** | Let one AP talk to several devices at the same time | Loading several trucks at once |
| **OFDMA** | Split one transmission among many devices by slicing the channel | One truck making many small deliveries in one trip |

A quick look at **QAM**, since it is the main speed lever. Higher-order QAM squeezes
more bits into every symbol (but needs a cleaner signal):

| Modulation | Bits per symbol | Showed up around |
|---|---|---|
| BPSK | 1 | the original 802.11 |
| QPSK | 2 | early Wi-Fi |
| 16-QAM | 4 | 802.11a/g |
| 64-QAM | 6 | 802.11a/g/n |
| 256-QAM | 8 | Wi-Fi 5 |
| **1024-QAM** | **10** | **Wi-Fi 6** |
| 4096-QAM | 12 | Wi-Fi 7 |

And the big idea that defines Wi-Fi 6, **OFDM vs OFDMA**:

- **OFDM (older):** the whole channel is handed to **one device per turn**. Everyone
  takes turns, which wastes time when lots of small devices are chatting.
- **OFDMA (Wi-Fi 6):** the channel is sliced into **resource units**, so **many
  devices are served in a single transmission**. This is why Wi-Fi 6 shines in
  crowded rooms — it is about *efficiency*, not just raw top speed.

---

## 5. The generations, 1997 to Wi-Fi 6

Here is the whole story on one timeline. Notice the Wi-Fi Alliance only started the
simple numbers (Wi-Fi 4 / 5 / 6) on **October 3, 2018**; everything before that got a
number applied in hindsight.

```mermaid
timeline
    title Wi-Fi standards, from the first one to Wi-Fi 6
    1997 : 802.11 (1 to 2 Mbit/s)
    1999 : 802.11b (11 Mbit/s, 2.4 GHz) : 802.11a (54 Mbit/s, 5 GHz)
    2003 : 802.11g (54 Mbit/s, 2.4 GHz)
    2009 : 802.11n = Wi-Fi 4 (up to 600 Mbit/s)
    2013 : 802.11ac = Wi-Fi 5 (up to ~6.9 Gbit/s)
    2019 : Wi-Fi CERTIFIED 6 program launches
    2021 : 802.11ax-2021 ratified = Wi-Fi 6 (up to ~9.6 Gbit/s) : Wi-Fi 6E adds the 6 GHz band
```

The same thing as a comparison table, so the deltas are obvious:

| Generation | IEEE standard | Year | Bands | Max channel width | Max QAM | Max streams | Peak rate | Signature feature |
|---|---|---|---|---|---|---|---|---|
| (legacy) | 802.11a/b/g | 1999 to 2003 | 2.4 / 5 GHz | 20 MHz | 64-QAM | 1 | 54 Mbit/s | first mainstream Wi-Fi |
| **Wi-Fi 4** | 802.11n | 2009 | 2.4 + 5 GHz | 40 MHz | 64-QAM | 4 | 600 Mbit/s | MIMO |
| **Wi-Fi 5** | 802.11ac | 2013 | 5 GHz | 160 MHz | 256-QAM | 8 | ~6.9 Gbit/s | downlink MU-MIMO |
| **Wi-Fi 6** | 802.11ax | 2019 / 2021 | 2.4 + 5 GHz | 160 MHz | 1024-QAM | 8 | ~9.6 Gbit/s | OFDMA |
| **Wi-Fi 6E** | 802.11ax | 2021 | + 6 GHz | 160 MHz | 1024-QAM | 8 | ~9.6 Gbit/s | adds 6 GHz spectrum |

An important distinction: the **IEEE standard** (e.g. 802.11ax) is the engineering
specification, while the **Wi-Fi Alliance name** (e.g. Wi-Fi 6) is the marketing and
certification label. They point at the same technology from two different angles.

---

## 6. Wi-Fi 6 in depth (our endpoint)

Wi-Fi 6 is IEEE **802.11ax**. The Wi-Fi CERTIFIED 6 program launched in **September
2019**, and the IEEE standard was ratified as **802.11ax-2021**. Its design goal is
the big mental shift: **efficiency and steady performance in dense, crowded places**,
not just a bigger headline speed.

| Feature | What it does | Mainly improves |
|---|---|---|
| **OFDMA** | Serves many devices in one transmission via resource units | Capacity in crowds |
| **1024-QAM** | 10 bits per symbol (up from 8), ~25% more peak throughput than Wi-Fi 5 | Raw speed |
| **MU-MIMO (up + down)** | Parallel streams to/from several devices (up to 8x8); Wi-Fi 5 was download only | Capacity |
| **BSS Coloring** | Tags each network with a "color" so devices ignore neighbors and reuse the channel | Performance in dense areas |
| **Target Wake Time (TWT)** | AP and device schedule wake/sleep windows | Battery life, IoT |

**Wi-Fi 6E** is not a new generation — it is the same 802.11ax technology extended
into the brand-new **6 GHz band** (the FCC opened 6 GHz in April 2020; the Wi-Fi 6E
certification program followed on January 7, 2021). More clean spectrum means wide
160 MHz channels that are actually usable, with no older devices cluttering the band.

---

## 7. So what actually "upgrades" with each number?

Pulling it together, here is the honest answer to "what changes when the number goes
up?" It is almost always some mix of:

- **Higher peak speed** — mostly from denser QAM and wider channels.
- **More capacity and efficiency in crowded places** — from more MIMO streams and,
  since Wi-Fi 6, OFDMA.
- **Lower latency and better battery behavior** — from features like BSS Coloring and
  TWT (Wi-Fi 6), and Multi-Link Operation (Wi-Fi 7).
- **New spectrum occasionally** — the 6 GHz band arrived with Wi-Fi 6E.

Roughly, peak rates climbed: Wi-Fi 4 ~600 Mbit/s → Wi-Fi 5 ~6.9 Gbit/s → Wi-Fi 6
~9.6 Gbit/s → Wi-Fi 7 ~23 Gbit/s.

And the key point for our project: **security rides on a separate track.** The Wi-Fi
number tells you about speed and efficiency; it does not tell you about encryption.

```mermaid
flowchart TB
    subgraph SPEED["Speed / efficiency track (IEEE 802.11)"]
        direction LR
        n[Wi-Fi 4<br/>802.11n] --> ac[Wi-Fi 5<br/>802.11ac] --> ax[Wi-Fi 6<br/>802.11ax] --> be[Wi-Fi 7<br/>802.11be]
    end
    subgraph SEC["Security track (Wi-Fi Alliance WPA)"]
        direction LR
        w1[WPA<br/>2003] --> w2[WPA2<br/>2004] --> w3[WPA3<br/>2018]
    end
    SPEED -.governed separately.- SEC
```

These two tracks only loosely line up in time. A device can be fast and poorly
secured, or secure and slow. That independence is exactly why our project looks at the
**security** that became mandatory in the move from Wi-Fi 6 to Wi-Fi 7, rather than at
raw speed.

---

## 8. Where this leads

We now have the full backdrop: radio bands, channels, the connect sequence, the speed
knobs, the generation history, and Wi-Fi 6 as the endpoint. From here the project
moves forward to:

1. **Wi-Fi 6 to Wi-Fi 7** — what the upgrade mandates, especially on the security side.
2. **Wi-Fi 7 (802.11be)** — Multi-Link Operation, 320 MHz channels, and required WPA3.

Those are covered in the main project README and research notes in the repository root.

---

## Sources

- Wi-Fi overview: https://en.wikipedia.org/wiki/Wi-Fi
- IEEE 802.11 standards and data rates: https://en.wikipedia.org/wiki/IEEE_802.11
- Wi-Fi 6 (802.11ax): https://en.wikipedia.org/wiki/Wi-Fi_6
- IEEE 802.11ax-2021 standard record: https://standards.ieee.org/standard/802_11ax-2021.html
- 2.4 vs 5 vs 6 GHz bands: https://www.netgear.com/hub/wifi/routers/difference-2-4-ghz-5-ghz-and-6-ghz/
- Channel width explained: https://www.purple.ai/en-gb/blogs/wifi-channel-width
- Channel overlap (1, 6, 11): https://www.netally.com/tech-tips/what-is-wifi-channel-overlap-and-why-does-it-matter/
- OFDMA in dense environments: https://www.purple.ai/en-us/guides/ofdma-explained-how-wifi-6-handles-dense-environments
- How a Wi-Fi connection works: https://netbeez.net/blog/how-wifi-connection-works/
- WPA 4-way handshake: https://networklessons.com/wireless/wpa-and-wpa2-4-way-handshake
- Wi-Fi Alliance introduces the Wi-Fi 6 naming (Oct 3, 2018): https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-introduces-wi-fi-6
- Wi-Fi 6E certification program (Jan 7, 2021): https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-delivers-wi-fi-6e-certification-program
- Intel Wi-Fi tutorial (PHY concepts): https://www.intel.com/content/dam/www/central-libraries/us/en/documents/2022-06/wi-fi-tutorial-long.pdf
