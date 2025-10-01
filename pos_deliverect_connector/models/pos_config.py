# -*- coding: utf-8 -*-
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


class PosConfig(models.Model):
    _inherit = 'pos.config'

    deliver_client_id = fields.Char(string='Client ID')
    deliver_client_secret = fields.Char(string='Client Secret')
    deliver_token = fields.Char(string='Token')
    deliver_account_id = fields.Char(string='Account ID')
    deliver_location_id = fields.Char(string='Location ID')
    deliver_channel_link_id = fields.Char(string='Channel Link ID')
    deliver_channel_scope = fields.Char(string='Channel Scope', default='channel')
    deliver_expire_period = fields.Float(string='Expiration Period')
    deliver_last_token_date = fields.Datetime(string='Last Token Date')
    deliver_expire_date = fields.Datetime(string='Expiration Date', compute='_get_expiration_date')

    @api.depends('deliver_expire_period','deliver_last_token_date')
    def _get_expiration_date(self):
        for rec in self:
            rec.deliver_expire_date = False
            if rec.deliver_last_token_date and rec.deliver_expire_period:
                rec.deliver_expire_date = rec.deliver_last_token_date + relativedelta(hours=rec.deliver_expire_period)



class ResConfig(models.TransientModel):
    _inherit = 'res.config.settings'

    deliver_client_id = fields.Char(string='Client ID',related="pos_config_id.deliver_client_id",required=True, readonly=False)
    deliver_client_secret = fields.Char(string='Client Secret',related="pos_config_id.deliver_client_secret",required=True, readonly=False)
    deliver_token = fields.Char(string='Token',related="pos_config_id.deliver_token")
    deliver_expire_period = fields.Float(string='Expiration Period(Hours)',related="pos_config_id.deliver_expire_period",)
    deliver_last_token_date = fields.Datetime(string='Last Token Date',related="pos_config_id.deliver_last_token_date",)
    deliver_expire_date = fields.Datetime(string='Expiration Date',related="pos_config_id.deliver_expire_date")
    deliver_account_id = fields.Char(string='Account ID',related="pos_config_id.deliver_account_id",required=True, readonly=False)
    deliver_location_id = fields.Char(string='Location ID',related="pos_config_id.deliver_location_id",required=True, readonly=False)
    deliver_channel_link_id = fields.Char(string='Channel Link ID',related="pos_config_id.deliver_channel_link_id",required=True, readonly=False)
    deliver_channel_scope = fields.Char(string='Channel Scope',related="pos_config_id.deliver_channel_scope",required=True, readonly=False)
