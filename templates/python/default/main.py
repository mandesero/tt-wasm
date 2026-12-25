import wit


@wit.guest
class WitWorld(wit.WorldExports):
    def add(self, a: int, b: int) -> int:
        return a + b
