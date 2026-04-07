from .engine import VaultEngine
from .interface import print_signature


def load(path=None):
    print_signature()

    engine = VaultEngine(base_path=path)
    engine.load()

    return engine