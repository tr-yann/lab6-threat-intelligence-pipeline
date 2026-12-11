[🇫🇷 Lire en Français](cti-architecture_fr.md) | 🇬🇧 English Version

# Threat Intelligence Architecture

## 1. The Intelligence Cycle
Threat Intelligence is not just a list of bad IPs. It is a process. Our architecture follows the standard intelligence cycle:
1. **Direction:** Management defines what threats matter (e.g., ransomware targeting the financial sector).
2. **Collection:** Gathering raw data (IOCs) from OSINT, commercial feeds, and ISACs.
3. **Processing:** Formatting raw data into a structured format (STIX/JSON) so machines can read it.
4. **Analysis:** Adding context. Is this IP a known nation-state actor or a low-level script kiddie?
5. **Dissemination:** Sharing the intelligence with the SOC for blocking and with the Board for risk management.

## 2. Component Design

### MISP (Platform)
- **Role:** The central repository for IOCs and threat events.
- **Why MISP?** It is the global standard for threat sharing. It automatically structures data into taxonomies (e.g., MITRE ATT&CK, Admiralty Code for source reliability).

### Python (Ingester)
- **Role:** Automation. Instead of analysts manually typing IPs into MISP, the Python script connects to the MISP API, creates an "Event" (an incident or campaign), and attaches "Attributes" (the specific IOCs like IPs, domains, or file hashes).

### The Output (Briefing)
- **Role:** Translating machine data into human decisions. The briefing tells the SOC what to block and tells the CISO what the business impact is.

