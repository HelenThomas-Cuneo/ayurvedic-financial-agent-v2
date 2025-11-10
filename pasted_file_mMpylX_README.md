# Ayurvedic Financial Agent - Production-Ready Template

## Overview

The **Ayurvedic Financial Agent** is an automated cryptocurrency investment system that applies ancient Ayurvedic principles to modern financial automation. It helps overcome psychological barriers to consistent investing by automating regular cryptocurrency purchases.

### Ayurvedic Principles Applied

- **Kapha Correction**: Overcomes financial inertia and hoarding tendencies through automated action
- **Vata Correction**: Ensures stability and consistency through scheduled, non-impulsive investments
- **Pitta Balance**: (Optional) Controlled risk management through limit orders

## Features

### ✅ Security Enhancements (v2.0)

1. **Functional HMAC-SHA256 Signing**: Complete JWT (ES256) authentication implementation for Coinbase Advanced Trade API
2. **Strict Environment Variable Enforcement**: No fallback to hardcoded credentials - prevents accidental exposure
3. **Clear Security Warnings**: Comprehensive documentation about API key security

### ✅ Real-World API Integration

1. **Coinbase Advanced Trade API**: Uses the latest v3 API endpoints (not legacy v2)
2. **Market Order Support**: Immediate execution at current market price
3. **Proper Request Structure**: Correct endpoint paths, headers, and body format

### ✅ Simulation/Live Toggle

- **`IS_SIMULATION = True`**: Safe testing mode - no real trades executed
- **`IS_SIMULATION = False`**: Live trading mode - real money transactions

## Installation

### Prerequisites

- Python 3.11 or higher
- Coinbase account with Advanced Trade access
- Coinbase Developer Platform API key (ECDSA/ES256 format)

### Dependencies

Install required Python packages:

```bash
pip3 install PyJWT cryptography requests
```

Or using sudo if needed:

```bash
sudo pip3 install PyJWT cryptography requests
```

## Configuration

### 1. Create Coinbase API Keys

1. Go to [Coinbase Developer Platform](https://portal.cdp.coinbase.com/)
2. Navigate to **API Keys** → **Secret API Keys**
3. Click **Create API key**
4. **IMPORTANT**: Select **ECDSA** as the signature algorithm (NOT Ed25519)
5. Set appropriate permissions:
   - **view**: Required for price checks
   - **trade**: Required for executing orders
6. Save your API key name and private key securely

### 2. Set Environment Variables

**CRITICAL**: Never hardcode API keys in the script!

```bash
# Set your API key (format: organizations/{org_id}/apiKeys/{key_id})
export CB_API_KEY="organizations/your-org-id/apiKeys/your-key-id"

# Set your API secret (EC private key in PEM format)
export CB_API_SECRET="-----BEGIN EC PRIVATE KEY-----
YOUR_PRIVATE_KEY_HERE
-----END EC PRIVATE KEY-----
"
```

**For persistent configuration**, add to your `~/.bashrc` or `~/.zshrc`:

```bash
echo 'export CB_API_KEY="organizations/your-org-id/apiKeys/your-key-id"' >> ~/.bashrc
echo 'export CB_API_SECRET="-----BEGIN EC PRIVATE KEY-----
YOUR_PRIVATE_KEY_HERE
-----END EC PRIVATE KEY-----
"' >> ~/.bashrc
source ~/.bashrc
```

### 3. Configure Investment Parameters

Edit the configuration section in `kapha_vata_autodeposit_agent_upgraded.py`:

```python
# Simulation/Live Toggle
IS_SIMULATION = True  # Set to False for live trading

# Investment Parameters
DEPOSIT_AMOUNT_USD = 50.00  # Amount in USD per execution
TARGET_CURRENCY = 'MATIC'   # Cryptocurrency to purchase (BTC, ETH, MATIC, etc.)
```

## Usage

### Test Mode (Simulation)

Safe testing without real money:

```bash
python3 kapha_vata_autodeposit_agent_upgraded.py
```

This will:
- Validate API credentials
- Fetch current prices
- Simulate the purchase
- Display estimated results
- **NOT execute real trades**

### Live Trading Mode

**⚠️ WARNING: This uses real money!**

1. Set `IS_SIMULATION = False` in the script
2. Ensure you have sufficient funds in your Coinbase account
3. Run the script:

```bash
python3 kapha_vata_autodeposit_agent_upgraded.py
```

### Automated Scheduling

For regular, automated investments (true Kapha/Vata correction), use cron:

```bash
# Edit crontab
crontab -e

# Add entry for weekly investment (every Monday at 9 AM)
0 9 * * 1 /usr/bin/python3 /path/to/kapha_vata_autodeposit_agent_upgraded.py

# Or daily investment at 9 AM
0 9 * * * /usr/bin/python3 /path/to/kapha_vata_autodeposit_agent_upgraded.py
```

## API Reference

### Key Methods

#### `_generate_jwt_token(method, path)`
Generates JWT token for API authentication using ES256 algorithm.

#### `_make_authenticated_request(method, endpoint, data)`
Makes authenticated requests to Coinbase Advanced Trade API.

#### `get_spot_price(product_id)`
Fetches current market price for a trading pair.

#### `execute_market_buy(product_id, quote_size)`
Executes a market buy order (immediate or cancel).

#### `execute_deposit_buy(amount_usd, target_currency)`
Main function: executes the Kapha/Vata financial correction.

## Security Best Practices

### ✅ DO

- Store API keys in environment variables
- Use IP allowlisting on Coinbase Developer Platform
- Start with small amounts in simulation mode
- Regularly rotate API keys
- Keep private keys secure and never share them
- Use ECDSA (ES256) key format for Coinbase App APIs

### ❌ DON'T

- Hardcode API keys in scripts
- Commit API keys to version control (Git)
- Share API keys via email or messaging
- Use Ed25519 keys (not supported by Coinbase App APIs)
- Run live mode without testing in simulation first

## Troubleshooting

### "API credentials not found"
- Ensure environment variables are set: `echo $CB_API_KEY`
- Check variable names: `CB_API_KEY` and `CB_API_SECRET`

### "Authentication failed"
- Verify you're using ECDSA (ES256) key format, not Ed25519
- Check API key has 'trade' permission enabled
- Ensure private key includes BEGIN/END markers

### "Insufficient funds"
- Check your Coinbase account balance
- Reduce `DEPOSIT_AMOUNT_USD` value

### "Invalid product_id"
- Verify the trading pair exists on Coinbase (e.g., 'BTC-USD', 'ETH-USD')
- Check spelling and format: `{BASE}-{QUOTE}`

## Course Integration

This script is designed as a **high-value deliverable** for students in the Ayurvedic Financial Automation course. It demonstrates:

1. **Real-world API integration** with proper authentication
2. **Security-first development** practices
3. **Production-ready code** structure
4. **Philosophical application** of ancient wisdom to modern technology

## License

This template is provided for educational purposes as part of the Ayurvedic Financial Agent course.

## Support

For questions about:
- **Course content**: Contact course instructor
- **Coinbase API**: See [Coinbase Developer Documentation](https://docs.cdp.coinbase.com/)
- **Technical issues**: Review error messages and troubleshooting section

## Version History

- **v2.0** (Current): Production-ready with JWT authentication, Advanced Trade API, simulation toggle
- **v1.0**: Conceptual model with placeholder authentication

---

**Disclaimer**: This software is for educational purposes. Cryptocurrency trading involves risk. Only invest what you can afford to lose. The authors are not responsible for any financial losses incurred through use of this software.
