# -*- coding: utf-8 -*-

import requests
import json

CLIENT_ID = "jXNUW8TVZQCTVPQZ"
CLIENT_SECRET = "d5hyxK99RDTFJ76X2FcusL07zDofRPvC"
TOKEN_URL = "https://api.staging.deliverect.com/oauth/token"


def get_access_token():
    payload = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "audience": "https://api.staging.deliverect.com",
        "grant_type": "token"
    }
    headers = {
        "accept": "application/json",
        "content-type": "application/json"
    }
    response = requests.post(TOKEN_URL, json=payload, headers=headers)
    if response.status_code == 200:
        token = response.json().get("access_token")
        print("✅ Access token retrieved.",response.json())
        return token
    else:
        print("❌ Failed to get access token:", response.status_code, response.text)
        return None


def send_product_and_category(token, account_id, location_id):


    url = "https://api.staging.deliverect.com/productAndCategories"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    payload = {
        "accountId": account_id,
        "locationId": location_id,
        "products": [
            {
                "plu": "item001",
                "name": "Test Burger",
                "categoryReference": "burgers",
                "price": 5000,
                "taxCategory": "standard",
                "description": "A burger created via productAndCategories endpoint."
            }
        ],
        "categories": [
            {
                "reference": "burgers",
                "name": "Burgers"
            }
        ]
    }
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code in [200, 201]:
        print("✅ Product + category synced successfully.")
        print(json.dumps(response.json(), indent=2))
    else:
        print("❌ Failed to send product:", response.status_code, response.text)


def send_test_order(token, channel_scope, channel_link_id):


    url = f"https://api.staging.deliverect.com/{channel_scope}/order/{channel_link_id}"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    payload = {
        "channelOrderId": "test-order-001",
        "channelOrderDisplayId": "TST001",
        "orderType": 2,
        "courier": "restaurant",
        "deliveryTime": "2025-09-15T18:30:00Z",
        "placedTime": "2025-09-15T18:00:00Z",
        "orderIsAlreadyPaid": True,
        "items": [
            {
                "plu": "item001",
                "quantity": 1,
                "name": "Test Burger",
                "price": 1000,
                "taxes": []
            }
        ],
        "customer": {
            "name": "Test Customer",
            "phone": "01000000000",
            "email": "test@example.com"
        },
        "deliveryAddress": {
            "street": "Test Street",
            "city": "Cairo",
            "postalCode": "12345",
            "country": "EG"
        },
        "payment": {
            "amount": 1000,
            "method": "card"
        }
    }
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 201:
        print("✅ Order created successfully!")
        print(json.dumps(response.json(), indent=2))
    else:
        print("❌ Failed to create order:", response.status_code, response.text)


def main():
    token = get_access_token()
    if not token:
        return

    account_id = "68c27dce64513197b557a75e"
    location_id = "68c27dd064513197b557a765"
    send_product_and_category(token, account_id, location_id)

    channel_scope = "channel"
    channel_link_id = "68c27dd064513197b557a767"
    send_test_order(token, channel_scope, channel_link_id)

if __name__ == "__main__":
    main()
