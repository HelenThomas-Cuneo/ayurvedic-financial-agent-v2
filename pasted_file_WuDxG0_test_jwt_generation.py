#!/usr/bin/env python3
"""
Test script to validate JWT generation logic for Coinbase Advanced Trade API.
This tests the JWT creation without making actual API calls.
"""

import jwt
import time
import uuid

# Test with a valid EC private key (for validation purposes only)
# In production, this would be your actual Coinbase API secret
DUMMY_PRIVATE_KEY = """-----BEGIN EC PRIVATE KEY-----
MHcCAQEEINllJ1c18HSNM6IoL0/Pd8d1hG7fGLsGvWwVYArfOO2doAoGCCqGSM49
AwEHoUQDQgAENnmQ2cFHqwS/N3oCcDz0hQcVkMjlJMcSbKLoUSEJ6/0hqxtJ2BXV
JlAc+P7C3pB5Y7Nrp0eGRQMn5dpPs3GMXg==
-----END EC PRIVATE KEY-----"""

DUMMY_API_KEY = "organizations/test-org/apiKeys/test-key-id"

def test_jwt_generation():
    """Test JWT token generation with ES256 algorithm."""
    print("Testing JWT Generation for Coinbase Advanced Trade API")
    print("="*60)
    
    # Test parameters
    method = "POST"
    path = "/api/v3/brokerage/orders"
    uri = f"{method} {path}"
    
    # JWT payload
    payload = {
        'sub': DUMMY_API_KEY,
        'iss': "coinbase-cloud",
        'nbf': int(time.time()),
        'exp': int(time.time()) + 120,
        'aud': ["cdp_service"],
        'uri': uri
    }
    
    print(f"\n1. Request URI: {uri}")
    print(f"2. Payload: {payload}")
    
    try:
        # Generate JWT token
        token = jwt.encode(
            payload,
            DUMMY_PRIVATE_KEY,
            algorithm='ES256',
            headers={'kid': DUMMY_API_KEY, 'nonce': str(uuid.uuid4())}
        )
        
        print(f"\n3. Generated JWT Token:")
        print(f"   {token[:50]}...{token[-50:]}")
        print(f"   Length: {len(token)} characters")
        
        # Decode to verify structure (without verification)
        decoded = jwt.decode(token, options={"verify_signature": False})
        print(f"\n4. Decoded Payload (unverified):")
        print(f"   {decoded}")
        
        print("\n✅ JWT Generation Test PASSED")
        print("The script can successfully generate ES256 JWT tokens.")
        return True
        
    except Exception as e:
        print(f"\n❌ JWT Generation Test FAILED")
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    success = test_jwt_generation()
    exit(0 if success else 1)
