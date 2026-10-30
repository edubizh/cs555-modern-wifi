# Breaking and Fixing WPA3: The Cryptography Behind the WiFi 6 to 7 Upgrade

**Team members:** Eli Dubizh and Riley Noggle

## Abstract

Every time someone joins a WiFi network, the password they enter never actually travels across the open air. The protocol that makes this work is WPA3, and the handshake at the heart of it is called SAE, which is also known as the Dragonfly key exchange. Our project studies the cryptography that arrived with the jump from WiFi 6 to WiFi 7, which is the point where WPA3 changed from an optional feature into a required one.

We chose this topic because it tells a complete and satisfying story. SAE is a clear example of a password authenticated key exchange, meaning a protocol that lets two devices prove they share the same password without ever sending it and without giving an attacker a way to guess passwords offline. In 2019 a group of researchers published a set of attacks named Dragonblood that broke parts of SAE using timing and cache side channels. The repair was a constant time method called Hash to Element, and it is now required on WiFi 7. Later research showed that even the repaired version could still leak, which is why the community has started moving toward code that is formally verified.

For the presentation and report we plan to do three things. First we will explain how SAE actually works, step by step, in plain language. Second we will show why the first design leaked secret information through side channels. Third we will show how the fix closes that gap and why the follow up research still mattered. We will build the talk around the original Dragonblood paper and the specification that defines Dragonfly, and we will tie each idea back to the topics we cover in class, such as Diffie Hellman key exchange, hashing a password into a mathematical group, and the way small timing differences can leak secrets.

If we have room we will also look at the new way WiFi 7 sets up keys when a single device talks over more than one radio link at the same time, since that design has to be careful about reusing values that are only supposed to be used once.

Our aim is simple. By the end a classmate should be able to follow the whole arc without getting lost. Here is the protocol, here is how it was broken, and here is how it was fixed.
