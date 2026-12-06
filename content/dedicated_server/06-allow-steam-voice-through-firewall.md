# Allow Steam Voice Through Your Firewall

## Dedicated Server Firewall Configuration for Steam Voice

TTT Classic's custom Steam Voice system (3D Positional Audio) requires specific network ports to be open on your server's firewall to function correctly.

**Note:** This is generally **only required for Dedicated Servers**. Host-run Listen Servers that utilize Steam Networking will automatically route traffic and punch through NAT/firewalls, meaning you do **not** need to open or forward any ports manually.

### Which Port to Open (Dedicated Servers Only)

- **Port**: **27030** (or the custom port set by the *`ttt_steam_voice_port`* CVar)
- **Protocol**: **UDP** (both inbound and outbound)

### Why This Is Required

Depending on your dedicated server's configured voice transport protocol (*`ttt_steam_voice_protocol`*):

- **Protocol 0 (Direct UDP)**: Clients establish direct UDP connections to the server's voice port. If UDP port 27030 is blocked, players will not receive or transmit voice data.
- **Protocol 2 (Steam Direct IP / SteamNetworkingSockets)**: The server establishes direct IP-to-IP voice connections authenticated through Steam. This bypasses the Steam relay servers for lower latency but requires the UDP voice port to be open to accept incoming traffic from clients.
- **Protocol 1 (Steam P2P Relay)**: Although packets are routed through Steam's P2P relay network, having your UDP ports open on a dedicated server facilitates a faster, direct connection fallback if a direct P2P route becomes available.

**Multi-server Hosting:** If you run multiple dedicated servers on the same machine, make sure each server is assigned a unique voice port (e.g., *27030*, *27031*, etc.) using *`ttt_steam_voice_port`*, and open each corresponding UDP port in your firewall.
