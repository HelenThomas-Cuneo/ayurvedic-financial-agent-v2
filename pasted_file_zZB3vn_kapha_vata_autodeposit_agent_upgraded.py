#!/usr/bin/env python3
# FILE: kapha_vata_autodeposit_agent.py
# COURSE MODULE: The Anti-Vata/Kapha Auto-Deposit Agent
# VERSION: 2.0 - Production-Ready Template with Coinbase Advanced Trade API

"""
Ayurvedic Financial Agent - Automated Cryptocurrency Investment System

This agent applies Ayurvedic principles to overcome financial inertia (Kapha) 
and instability (Vata) through automated, consistent cryptocurrency purchases.

SECURITY WARNING: Never hardcode API keys in this file. Always use environment variables.
Exposing your API secret allows anyone to access your account and transfer funds.
"""

import os
import sys
import hmac
import hashlib
import time
import json
import requests
import uuid
from datetime import datetime
from typing import Dict, Optional, Tuple

# ============================================================================
# CONFIGURATION - SIMULATION/LIVE TOGGLE
# ============================================================================
# Set to False to enable LIVE TRADING with real money
# Set to True for safe simulation mode (no real trades executed)
IS_SIMULATION = True

# ============================================================================
# SECURITY: API CREDENTIALS (MUST BE SET AS ENVIRONMENT VARIABLES)
# ============================================================================
# CRITICAL: These must be set as environment variables before running:
#   export CB_API_KEY="organizations/{org_id}/apiKeys/{key_id}"
#   export CB_API_SECRET="-----BEGIN EC PRIVATE KEY-----\n...\n-----END EC PRIVATE KEY-----\n"
#
# NEVER commit actual API keys to version control!
# NEVER hardcode API keys in this file!
# Anyone with your API_SECRET can drain your account!

API_KEY = os.environ.get("CB_API_KEY")
API_SECRET = os.environ.get("CB_API_SECRET")

# Validate that credentials are set
if not API_KEY or not API_SECRET:
    print("ERROR: API credentials not found in environment variables!")
    print("Please set CB_API_KEY and CB_API_SECRET before running.")
    print("\nExample:")
    print('  export CB_API_KEY="organizations/YOUR_ORG/apiKeys/YOUR_KEY_ID"')
    print('  export CB_API_SECRET="-----BEGIN EC PRIVATE KEY-----\\nYOUR_KEY\\n-----END EC PRIVATE KEY-----\\n"')
    sys.exit(1)

# ============================================================================
# AYURVEDIC PARAMETERS (Dosha-Based Configuration)
# ============================================================================
# Kapha Correction: Automate MOVEMENT (overcomes inertia/hoarding tendency)
# Vata Correction: Automate STABILITY (ensures consistent, non-impulsive action)
# Pitta Correction: Controlled risk through limit orders (optional)

DEPOSIT_AMOUNT_USD = 50.00  # Amount in USD to invest per execution
TARGET_CURRENCY = 'MATIC'   # Cryptocurrency to purchase (e.g., BTC, ETH, MATIC)
PRODUCT_ID = f'{TARGET_CURRENCY}-USD'  # Trading pair format for Coinbase

# ============================================================================
# COINBASE ADVANCED TRADE API CONFIGURATION
# ============================================================================
BASE_URL = "https://api.coinbase.com"
API_VERSION = "api/v3/brokerage"

# ============================================================================
# CORE AGENT CLASS
# ============================================================================
class AyurvedicFinancialAgent:
    """
    Automated cryptocurrency investment agent based on Ayurvedic principles.
    
    Uses Coinbase Advanced Trade API with JWT authentication (ES256 algorithm).
    Supports both simulation mode and live trading.
    """
    
    def __init__(self, api_key: str, api_secret: str, simulation_mode: bool = True):
        """
        Initialize the Ayurvedic Financial Agent.
        
        Args:
            api_key: Coinbase API key (organizations/{org_id}/apiKeys/{key_id})
            api_secret: Coinbase API secret (EC private key in PEM format)
            simulation_mode: If True, simulates trades without executing them
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.simulation_mode = simulation_mode
        self.base_url = BASE_URL
        
        # Display mode warning
        mode = "SIMULATION" if simulation_mode else "LIVE TRADING"
        print(f"\n{'='*60}")
        print(f"  AYURVEDIC FINANCIAL AGENT - {mode} MODE")
        print(f"{'='*60}\n")
        
        if not simulation_mode:
            print("⚠️  WARNING: LIVE TRADING MODE ENABLED ⚠️")
            print("Real money will be used for transactions!")
            print()

    def _generate_jwt_token(self, method: str, path: str) -> str:
        """
        Generate JWT token for Coinbase Advanced Trade API authentication.
        
        Uses ES256 (ECDSA with P-256 curve) algorithm as required by Coinbase.
        
        Args:
            method: HTTP method (GET, POST, etc.)
            path: API endpoint path (e.g., /api/v3/brokerage/orders)
            
        Returns:
            JWT token string
        """
        try:
            # Import JWT library (requires PyJWT with cryptography support)
            import jwt
        except ImportError:
            print("ERROR: PyJWT library not found!")
            print("Install with: pip3 install PyJWT[crypto] cryptography")
            sys.exit(1)
        
        # Generate unique request identifier
        request_path = path
        
        # Create JWT URI (format required by Coinbase)
        uri = f"{method} {request_path}"
        
        # JWT payload
        payload = {
            'sub': self.api_key,
            'iss': "coinbase-cloud",
            'nbf': int(time.time()),
            'exp': int(time.time()) + 120,  # Token expires in 2 minutes
            'aud': ["cdp_service"],
            'uri': uri
        }
        
        # Generate JWT using ES256 algorithm
        token = jwt.encode(
            payload,
            self.api_secret,
            algorithm='ES256',
            headers={'kid': self.api_key, 'nonce': str(uuid.uuid4())}
        )
        
        return token

    def _make_authenticated_request(
        self, 
        method: str, 
        endpoint: str, 
        data: Optional[Dict] = None
    ) -> Dict:
        """
        Make an authenticated request to Coinbase Advanced Trade API.
        
        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint (e.g., /api/v3/brokerage/orders)
            data: Request body data (for POST requests)
            
        Returns:
            Response JSON as dictionary
        """
        # Generate JWT token for this specific request
        jwt_token = self._generate_jwt_token(method, endpoint)
        
        # Construct headers
        headers = {
            'Authorization': f'Bearer {jwt_token}',
            'Content-Type': 'application/json'
        }
        
        # Full URL
        url = f"{self.base_url}{endpoint}"
        
        # Make request
        try:
            if method == 'POST':
                response = requests.post(url, headers=headers, json=data, timeout=10)
            elif method == 'GET':
                response = requests.get(url, headers=headers, timeout=10)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            # Check for HTTP errors
            response.raise_for_status()
            
            return response.json()
            
        except requests.exceptions.RequestException as e:
            print(f"API Request Error: {e}")
            if hasattr(e, 'response') and e.response is not None:
                try:
                    error_detail = e.response.json()
                    print(f"Error Details: {json.dumps(error_detail, indent=2)}")
                except:
                    print(f"Response Text: {e.response.text}")
            raise

    def get_spot_price(self, product_id: str = PRODUCT_ID) -> Optional[float]:
        """
        Get the current spot price for a trading pair.
        
        Args:
            product_id: Trading pair (e.g., 'BTC-USD', 'MATIC-USD')
            
        Returns:
            Current price as float, or None if error
        """
        try:
            # Use public endpoint (no authentication required)
            url = f"{self.base_url}/api/v3/brokerage/products/{product_id}"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            price = float(data.get('price', 0))
            
            return price if price > 0 else None
            
        except Exception as e:
            print(f"Error fetching spot price: {e}")
            return None

    def execute_market_buy(
        self, 
        product_id: str, 
        quote_size: float
    ) -> Tuple[bool, Dict]:
        """
        Execute a market buy order (immediate or cancel).
        
        This is the core function for Kapha/Vata correction:
        - Kapha: Overcomes inertia by executing the trade automatically
        - Vata: Ensures stability through consistent, scheduled action
        
        Args:
            product_id: Trading pair (e.g., 'BTC-USD', 'MATIC-USD')
            quote_size: Amount in quote currency (USD) to spend
            
        Returns:
            Tuple of (success: bool, response: dict)
        """
        print(f"[{datetime.now().isoformat()}] Preparing market buy order...")
        print(f"  Product: {product_id}")
        print(f"  Amount: ${quote_size:.2f} USD")
        
        # Generate unique client order ID
        client_order_id = f"ayurveda-{int(time.time())}-{uuid.uuid4().hex[:8]}"
        
        # Construct order request body
        order_data = {
            "client_order_id": client_order_id,
            "product_id": product_id,
            "side": "BUY",
            "order_configuration": {
                "market_market_ioc": {
                    "quote_size": str(quote_size)
                }
            }
        }
        
        if self.simulation_mode:
            # SIMULATION MODE: Don't execute real trade
            print("\n🔵 SIMULATION MODE - No real trade executed")
            
            # Get current price for simulation
            current_price = self.get_spot_price(product_id)
            
            if current_price:
                estimated_coins = quote_size / current_price
                print(f"  Estimated purchase: {estimated_coins:.6f} {product_id.split('-')[0]}")
                print(f"  Current price: ${current_price:.2f}")
            
            # Simulate successful response
            simulated_response = {
                "success": True,
                "success_response": {
                    "order_id": f"simulated-{uuid.uuid4().hex}",
                    "product_id": product_id,
                    "side": "BUY",
                    "client_order_id": client_order_id
                },
                "simulated": True
            }
            
            return True, simulated_response
        
        else:
            # LIVE MODE: Execute real trade
            print("\n🔴 LIVE TRADING MODE - Executing real trade...")
            
            try:
                endpoint = f"/{API_VERSION}/orders"
                response = self._make_authenticated_request('POST', endpoint, order_data)
                
                if response.get('success'):
                    print("✅ Order executed successfully!")
                    return True, response
                else:
                    print("❌ Order failed!")
                    print(f"Response: {json.dumps(response, indent=2)}")
                    return False, response
                    
            except Exception as e:
                print(f"❌ Order execution error: {e}")
                return False, {"error": str(e)}

    def execute_deposit_buy(
        self, 
        amount_usd: float, 
        target_currency: str
    ) -> bool:
        """
        Main execution function: Deposit and buy cryptocurrency.
        
        This function embodies the Ayurvedic correction:
        - Kapha Action: Overcomes financial inertia by executing trade
        - Vata Action: Ensures consistency and stability over time
        
        Args:
            amount_usd: Amount in USD to invest
            target_currency: Cryptocurrency symbol (e.g., 'BTC', 'MATIC')
            
        Returns:
            True if successful, False otherwise
        """
        print(f"\n{'='*60}")
        print(f"  ANTI-DOSHA AGENT ACTIVATED")
        print(f"{'='*60}")
        print(f"Timestamp: {datetime.now().isoformat()}")
        print(f"Action: Kapha/Vata Financial Correction")
        print(f"Investment Amount: ${amount_usd:.2f} USD")
        print(f"Target Asset: {target_currency}")
        print(f"{'='*60}\n")
        
        product_id = f"{target_currency}-USD"
        
        try:
            # Execute market buy order
            success, response = self.execute_market_buy(product_id, amount_usd)
            
            if success:
                print("\n✅ FINANCIAL CORRECTION SUCCESSFUL")
                print("   Kapha: Movement achieved (inertia overcome)")
                print("   Vata: Stability reinforced (consistent action)")
                
                if not self.simulation_mode:
                    order_id = response.get('success_response', {}).get('order_id', 'N/A')
                    print(f"   Order ID: {order_id}")
                
                return True
            else:
                print("\n❌ FINANCIAL CORRECTION FAILED")
                print("   Check API credentials and account balance")
                return False
                
        except Exception as e:
            print(f"\n❌ TRANSACTION FAILED: {e}")
            return False


# ============================================================================
# MAIN EXECUTION
# ============================================================================
def main():
    """
    Main execution function for the Ayurvedic Financial Agent.
    
    This would typically be called by:
    - A cron job for scheduled execution
    - A Manus AI agent for automated dosha-based triggers
    - Manual execution for testing
    """
    print("\n" + "="*60)
    print("  AYURVEDIC FINANCIAL AGENT")
    print("  Automated Cryptocurrency Investment System")
    print("="*60)
    
    # Initialize agent
    agent = AyurvedicFinancialAgent(
        api_key=API_KEY,
        api_secret=API_SECRET,
        simulation_mode=IS_SIMULATION
    )
    
    # Execute the core anti-Kapha/Vata action
    success = agent.execute_deposit_buy(
        amount_usd=DEPOSIT_AMOUNT_USD,
        target_currency=TARGET_CURRENCY
    )
    
    # Final status report
    print("\n" + "="*60)
    if success:
        print("  AGENT STATUS: SUCCESS ✅")
        print("  Financial movement achieved.")
        print("  Kapha/Vata blind spot corrected.")
    else:
        print("  AGENT STATUS: FAILED ❌")
        print("  Check API keys, account balance, and error messages above.")
    print("="*60 + "\n")
    
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
