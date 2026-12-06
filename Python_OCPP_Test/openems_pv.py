"""Nur lesende Verbindung zum simulierten PV-Zähler in OpenEMS Edge."""

import asyncio
import json
import logging
import math
from time import time
from uuid import uuid4

import websockets


class OpenEmsPvReader:
    CHANNEL = 'meter1/ActivePower'  # Simulator.ProductionMeter.Acting in dieser Konfiguration
    MAX_SAMPLE_AGE_SECONDS = 5

    def __init__(self, url, password):
        self.url = url
        self.password = password
        self.latest = None

    def sample_at(self, timestamp):
        point = self.latest
        if point and abs(timestamp - point[0]) <= self.MAX_SAMPLE_AGE_SECONDS:
            return point
        return None

    async def run(self):
        while True:
            try:
                async with websockets.connect(self.url) as socket:
                    await self._subscribe(socket)
                    while True:
                        message = json.loads(await asyncio.wait_for(socket.recv(), timeout=10))
                        self._record(message)
            except (OSError, ValueError, asyncio.TimeoutError, websockets.exceptions.WebSocketException) as exc:
                logging.getLogger(__name__).debug('OpenEMS PV-Daten nicht verfügbar: %s', type(exc).__name__)
            finally:
                self.latest = None
            await asyncio.sleep(5)

    async def _subscribe(self, socket):
        await self._rpc(socket, 'authenticateWithPassword', {'password': self.password})
        await self._rpc(socket, 'edgeRpc', {'edgeId': '0', 'payload': {
            'jsonrpc': '2.0', 'id': str(uuid4()), 'method': 'subscribeChannels',
            'params': {'count': 0, 'channels': [self.CHANNEL]},
        }})

    async def _rpc(self, socket, method, params):
        request_id = str(uuid4())
        await socket.send(json.dumps({'jsonrpc': '2.0', 'id': request_id, 'method': method, 'params': params}))

        async def receive_reply():
            while True:
                response = json.loads(await socket.recv())
                if response.get('id') == request_id:
                    payload = (response.get('result') or {}).get('payload') or {}
                    if 'error' in response or 'error' in payload:
                        raise ValueError(f'OpenEMS RPC fehlgeschlagen: {method}')
                    return
                self._record(response)
        await asyncio.wait_for(receive_reply(), timeout=5)

    def _record(self, message):
        if message.get('method') != 'edgeRpc':
            return
        payload = message.get('params', {}).get('payload', {})
        if payload.get('method') != 'currentData':
            return
        values = payload.get('params', {})
        if self.CHANNEL in values:
            value = values[self.CHANNEL]
            self.latest = (time(), max(0, value)) if type(value) in (int, float) and math.isfinite(value) else None
