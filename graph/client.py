from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from neo4j import AsyncDriver, AsyncGraphDatabase


@asynccontextmanager
async def neo4j_driver(uri: str, user: str, password: str) -> AsyncIterator[AsyncDriver]:
    driver = AsyncGraphDatabase.driver(uri, auth=(user, password))
    try:
        await driver.verify_connectivity()
        yield driver
    finally:
        await driver.close()
