# Peptide WooCommerce Builder — MCP Server
## Local Terminal Setup Guide

This MCP server gives Claude tools specifically built for peptide research
WooCommerce websites — compliance checks, product listings, code snippets,
payment processor guidance, and more.

---

## What This Server Does

When running in your terminal, Claude gains 8 specialized tools:

| Tool | What It Does |
|---|---|
| `peptide_get_disclaimer` | Returns correct FDA/RUO disclaimer text for any page placement |
| `peptide_compliance_check` | Scans your copy for forbidden language + suggests safe alternatives |
| `peptide_generate_product_listing` | Creates complete WooCommerce product content for any peptide |
| `peptide_get_page_copy` | Writes compliant copy for home, about, FAQ, RUO policy pages |
| `peptide_get_plugin_stack` | Returns curated plugin list based on your budget + features |
| `peptide_get_payment_processors` | High-risk processor recommendations based on your situation |
| `peptide_generate_site_architecture` | Full page map + URL structure for your peptide store |
| `peptide_get_code_snippet` | Copy-paste PHP/JS code for checkout, webhooks, calculator, etc. |

---

## Step 1 — Install Python Requirements

Open your terminal and run:

```bash
pip install mcp
```

Or if you use pip3:
```bash
pip3 install mcp
```

---

## Step 2 — Test the Server

In your terminal, navigate to the folder containing `peptide_wp_mcp.py` and run:

```bash
python peptide_wp_mcp.py
```

If it starts without errors, you'll see it waiting for input.
Press Ctrl+C to stop — that's correct. It works.

---

## Step 3 — Add to Claude Desktop

Claude Desktop is the app on your Mac or Windows computer that lets you run
Claude with custom tools. This is what "running in your terminal" means — your
computer becomes the server.

### Find Your Claude Desktop Config File

**On Mac:**
```
~/Library/Application Support/Claude/claude_desktop_config.json
```

**On Windows:**
```
%APPDATA%\Claude\claude_desktop_config.json
```

### Edit the Config File

Open it in any text editor (Notepad, TextEdit, VS Code) and add this:

```json
{
  "mcpServers": {
    "peptide-wp-builder": {
      "command": "python",
      "args": ["/FULL/PATH/TO/peptide_wp_mcp.py"]
    }
  }
}
```

**Replace `/FULL/PATH/TO/peptide_wp_mcp.py`** with the actual path on your computer.

**Example on Mac:**
```json
{
  "mcpServers": {
    "peptide-wp-builder": {
      "command": "python3",
      "args": ["/Users/kel/peptide-wp-builder/mcp-server/peptide_wp_mcp.py"]
    }
  }
}
```

**Example on Windows:**
```json
{
  "mcpServers": {
    "peptide-wp-builder": {
      "command": "python",
      "args": ["C:\\Users\\kel\\peptide-wp-builder\\mcp-server\\peptide_wp_mcp.py"]
    }
  }
}
```

### Restart Claude Desktop

Quit completely and reopen. You should see the tools available.

---

## Step 4 — Add to Claude Code (Terminal)

If you use Claude Code (the command-line version), add to your project's
`.mcp.json` file:

```json
{
  "mcpServers": {
    "peptide-wp-builder": {
      "command": "python3",
      "args": ["/full/path/to/peptide_wp_mcp.py"],
      "transport": "stdio"
    }
  }
}
```

---

## How to Use It (Example Prompts for Claude)

Once the server is running and connected, you can say things like:

- *"Generate a product listing for BPC-157 in 5mg and 10mg concentrations"*
- *"Check this text for FDA compliance: [paste your copy here]"*
- *"Give me the footer disclaimer text for my peptide site"*
- *"What payment processors should I use? I'm a new business expecting under $10K/month"*
- *"Generate the full site architecture for Foreman Peptides with a calculator and 20 products"*
- *"Give me the n8n webhook code snippet"*
- *"What plugin stack do I need? Mid-tier budget, I want memberships and crypto payments"*

---

## Troubleshooting

**"python not found" error:**
Try replacing `python` with `python3` in the config.

**"mcp not found" error:**
Run: `pip install mcp` or `pip3 install mcp`

**Claude doesn't see the tools:**
- Make sure you fully quit and restarted Claude Desktop
- Check that the file path in the config is correct (no typos)
- Make sure the Python file exists at that exact path

**Test the path is right:**
In terminal: `python3 /your/path/to/peptide_wp_mcp.py`
If it runs without error, the path is correct.

---

## Updating the Server

To add new tools or update existing ones, edit `peptide_wp_mcp.py` directly.
No need to reinstall — just save the file and restart Claude Desktop.

---

## Files in This Package

```
peptide-wp-builder/
├── mcp-server/
│   ├── peptide_wp_mcp.py     ← The MCP server (run this)
│   └── README.md              ← This file
└── skill/
    ├── SKILL.md               ← Main Claude skill file
    └── agents/
        ├── compliance-agent.md
        ├── design-agent.md
        ├── store-setup-agent.md
        └── payment-agent.md
```
