"""All three sessions returned the identical function in factory.py."""
import asyncio
from field.run_local import run
from field.agents.factory import make_worker

if __name__ == '__main__':
    asyncio.run(run(make_worker))
