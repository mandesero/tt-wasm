import twr_python_sdk
twr_python_sdk.install(ports=['ssl', 'asyncio_dns'])

import wit


@wit.guest
class WitWorld(wit.WorldExports):
    def add(self, a: int, b: int) -> int:
        return a + b
