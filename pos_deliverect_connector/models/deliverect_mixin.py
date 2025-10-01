import logging
import pytz
_logger = logging.getLogger(__name__)
from datetime import datetime, date, timedelta, time
from dateutil.relativedelta import relativedelta
from odoo import models, fields, tools, api, exceptions, _
from odoo.exceptions import UserError, ValidationError
from odoo.tools.misc import format_date
import requests
import json

# CLIENT_ID = "jXNUW8TVZQCTVPQZ"
# CLIENT_SECRET = "d5hyxK99RDTFJ76X2FcusL07zDofRPvC"
TOKEN_URL = "https://api.staging.deliverect.com/oauth/token"


class DeliverectMixin(models.AbstractModel):
    _name = 'deliverect.mixin'


    @api.model
    def get_access_token(self, config_id):
        config = self.env['pos.config'].sudo().browse(config_id)
        if config.deliver_token:
            if fields.Datetime.now < config.deliver_expire_date:
                return config.deliver_token
        client_id = config.deliver_client_id
        client_secret = config.deliver_client_secret
        if not client_id or not client_secret:
            raise ValidationError(_("Please Set The Client ID And Client Secret From POS Configration Settings"))
        payload = {
            "client_id": client_id,
            "client_secret": client_secret,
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
            expires_in = response.json().get("expires_in")
            config.sudo().update({
                'deliver_token':token,
                'deliver_expire_period':expires_in/3600,
                'deliver_last_token_date':fields.Datetime.now(),
            })
            print("✅ Access token retrieved.",response.json())
            return token
        else:
            print("❌ Failed to get access token:", response.status_code, response.text)
            return None

    @api.model
    def send_product_and_category(self,config_id):
        url = "https://api.staging.deliverect.com/productAndCategories"
        config = self.env['pos.config'].sudo().browse(config_id)
        if config.deliver_token:
            if fields.Datetime.now < config.deliver_expire_date:
                token = config.deliver_token
            else:
                token = self.get_access_token(config_id)
        else:
            token = self.get_access_token(config_id)
        if not token:
            return
        account_id = config.deliver_account_id
        location_id = config.deliver_location_id
        if not account_id or not location_id:
            raise ValidationError(_("Please Set The Account ID And Location ID From POS Configration Settings"))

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
