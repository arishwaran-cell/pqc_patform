from typing import Protocol

from aiokafka import AIOKafkaProducer
from pydantic import BaseModel

from events.contracts import EventEnvelope


class EventPublisher(Protocol):
    async def publish[T: BaseModel](self, topic: str, envelope: EventEnvelope[T]) -> None: ...


class KafkaEventPublisher:
    def __init__(self, bootstrap_servers: str) -> None:
        self._producer = AIOKafkaProducer(bootstrap_servers=bootstrap_servers)
        self._started = False

    async def start(self) -> None:
        if not self._started:
            await self._producer.start()
            self._started = True

    async def stop(self) -> None:
        if self._started:
            await self._producer.stop()
            self._started = False

    async def publish[T: BaseModel](self, topic: str, envelope: EventEnvelope[T]) -> None:
        if not self._started:
            await self.start()
        key = envelope.idempotency_key.encode("utf-8")
        value = envelope.model_dump_json().encode("utf-8")
        await self._producer.send_and_wait(topic, value=value, key=key)
