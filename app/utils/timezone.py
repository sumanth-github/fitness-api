from datetime import datetime
import pytz

IST = pytz.timezone('Asia/Kolkata')

def convert_to_ist(dt: datetime) -> datetime:
    """Convert datetime to IST timezone"""
    if dt.tzinfo is None:
        # Assume UTC if no timezone info
        dt = pytz.UTC.localize(dt)
    return dt.astimezone(IST)

def get_ist_now() -> datetime:
    """Get current datetime in IST"""
    return datetime.now(IST)
