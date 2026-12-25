import time
from collections import deque

from pypresence import AioPresence
from pypresence.types import ActivityType, StatusDisplayType


def fit(text):
    text = text[:128]
    return text if len(text) >= 2 else text + " ♪"


class DiscordSink:
    def __init__(self, client_id):
        self.client_id = client_id
        self.rpc = None
        self.sent = deque()
        self.last = None

    async def show(self, line, label, art=None):
        if (line, label) == self.last:
            return
        now = time.monotonic()
        while self.sent and now - self.sent[0] > 20:
            self.sent.popleft()
        if len(self.sent) >= 5:
            return
        self.sent.append(now)
        try:
            if self.rpc is None:
                rpc = AioPresence(self.client_id)
                await rpc.connect()
                self.rpc = rpc
            await self.rpc.update(
                activity_type=ActivityType.LISTENING,
                status_display_type=StatusDisplayType.DETAILS,
                details=fit(line) if line else None,
                state=fit(label),
                large_image=art,
            )
            self.last = (line, label)
        except Exception as error:
            print("Discord unavailable:", error)
            self.rpc = None

    async def clear(self):
        if self.rpc and self.last:
            try:
                await self.rpc.clear()
            except Exception:
                self.rpc = None
        self.last = None