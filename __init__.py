import time
from datetime import datetime, timezone

# Epoch: 2020-01-01T00:00:00Z
EPOCH_2020 = datetime(2020, 1, 1, tzinfo=timezone.utc)


def base36_encode(num: int) -> str:
    """
    Base-36 milliseconds since 2020-01-01.
    Grows by one character when exceeding powers of 36
    (~2109, ~117,720 AD, etc). Widen as needed, future being.
    """
    chars = "0123456789abcdefghijklmnopqrstuvwxyz"

    if num == 0:
        return "0"

    out = []
    while num:
        num, rem = divmod(num, 36)
        out.append(chars[rem])

    return "".join(reversed(out))


class Epoch36Timestamp:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {}}

    @classmethod
    def IS_CHANGED(cls):
        # Force ComfyUI to re-run this node every execution.
        # The output is time-dependent and must not be cached.
        return time.time()

    RETURN_TYPES = ("STRING", "INT")
    RETURN_NAMES = ("epoch36", "milliseconds")
    FUNCTION = "get_timestamp"
    CATEGORY = "utils/time"

    def get_timestamp(self):
        now = datetime.now(timezone.utc)
        milliseconds = int((now - EPOCH_2020).total_seconds() * 1000)
        return (base36_encode(milliseconds), milliseconds)


NODE_CLASS_MAPPINGS = {
    "Epoch36 Timestamp": Epoch36Timestamp
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "Epoch36 Timestamp"
}
