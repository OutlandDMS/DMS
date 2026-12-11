"""
Thin Twilio SMS helper. Reads credentials from Config (env vars only).

Supports either an API Key (SID + Secret, with the Account SID) or the classic
Account SID + Auth Token. If Twilio isn't configured or the library isn't
installed, send_sms() returns (False, reason) instead of raising, so the app
keeps working without SMS.
"""
from config import Config


def is_configured():
    has_from = bool(Config.TWILIO_FROM_NUMBER)
    has_key = bool(Config.TWILIO_API_KEY_SID and Config.TWILIO_API_KEY_SECRET
                   and Config.TWILIO_ACCOUNT_SID)
    has_token = bool(Config.TWILIO_ACCOUNT_SID and Config.TWILIO_AUTH_TOKEN)
    return has_from and (has_key or has_token)


def _client():
    from twilio.rest import Client
    if Config.TWILIO_API_KEY_SID and Config.TWILIO_API_KEY_SECRET:
        # API Key auth: Client(api_key_sid, api_key_secret, account_sid)
        return Client(Config.TWILIO_API_KEY_SID,
                      Config.TWILIO_API_KEY_SECRET,
                      Config.TWILIO_ACCOUNT_SID)
    return Client(Config.TWILIO_ACCOUNT_SID, Config.TWILIO_AUTH_TOKEN)


def send_sms(to_number, body):
    """
    Returns (ok, info). On success info is the message SID; on failure it's a
    short reason string suitable for showing to the user.
    """
    if not is_configured():
        return False, "Twilio is not configured. Add credentials in Railway variables."
    if not to_number:
        return False, "No destination phone number."
    try:
        msg = _client().messages.create(
            to=to_number,
            from_=Config.TWILIO_FROM_NUMBER,
            body=body,
        )
        return True, msg.sid
    except Exception as e:  # network, auth, unverified number, etc.
        return False, str(e)
