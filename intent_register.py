# intent_registry.py
from .intents import create_order, cancel_order, track_order

INTENT_MAP = {
    "create_order": create_order,
    "cancel_order": cancel_order,
    "track_order": track_order,
}
