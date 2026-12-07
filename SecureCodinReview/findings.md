## Review scope and method

**Target:** `BasicNetworkSniffer/main.py`  
**Language:** Python, using Scapy  
**Method:** Manual source-code review

**Areas reviewed:** Packet capture settings, packet parsing, payload display, DNS handling, and protocol counting.

**Scope notes:** The capture is limited to 100 packets and uses `store=0`, so Scapy does not keep the captured packets in its result list. The filter is `ip`, so this version handles IPv4 traffic and does not inspect IPv6 packets. The review records source-code observations; it does not include a separate controlled dynamic test.

## SC-01: Packet payload preview may expose sensitive data

**Severity:** Medium, depending on the traffic being captured  
**Location:** `BasicNetworkSniffer/main.py`, the `if Raw in packet` block

**Observation:** The program prints up to 32 bytes from each packet’s raw payload to the terminal.

**Risk:** If captured traffic is unencrypted, the preview may reveal private information or part of a credential. Terminal output may also be seen by someone nearby or copied into screenshots and logs.

**Recommendation:** Hide payload previews by default. If they are needed for learning, make them an explicit option and remind the user to capture only authorized traffic and avoid sharing the output.

## Other observations
    - The code decodes a DNS query into name, but never prints or uses it, so the query name won’t appear in the output.
    - The ip filter and IP check mean this version doesn’t inspect IPv6 packets.

## Overall assessment

The manual review identified one privacy-related security finding: packet payload previews may expose sensitive data in terminal output. The review also found functional and coverage limitations listed above. No other security issues were identified in the code reviewed.

## Recommended actions

1. Hide payload previews by default and make them an explicit option.
2. Clearly document that the current version inspects IPv4 traffic only.
3. Use `store=False` for clarity when disabling packet storage.