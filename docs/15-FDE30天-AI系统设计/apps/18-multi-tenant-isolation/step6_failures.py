"""Step 6, failure modes: follow the data off the happy path."""
import hashlib

from step3_data import TenantContext, sign, verify


def make_job(tenant: str, task: str) -> str:
    """Background workers have no session, so the job carries a signed tenant."""
    return sign(f"{tenant}|{task}")


def run_job(job: str, store) -> int:
    tenant, _task = verify(job).split("|")
    ctx = TenantContext(tenant, "worker", frozenset({"everyone"}))
    return len(store.scoped(ctx).search("the project"))


def ingest_minutes(chunks: int = 10_000_000, pool_per_s: int = 2_000, tenant_share: float = 1.0) -> float:
    """Capping one tenant's share keeps its huge re-index from blocking everyone else."""
    return chunks / (pool_per_s * tenant_share) / 60


class Vault:
    """Per-tenant keys. TOY cipher for illustration only: use your cloud's key service."""

    def __init__(self):
        self.keys = {}

    def _xor(self, tenant, data: bytes) -> bytes:
        stream = hashlib.shake_256(self.keys[tenant]).digest(len(data))
        return bytes(a ^ b for a, b in zip(data, stream))

    def encrypt(self, tenant: str, text: str) -> bytes:
        self.keys.setdefault(tenant, hashlib.sha256(f"key-{tenant}".encode()).digest())
        return self._xor(tenant, text.encode())

    def decrypt(self, tenant: str, blob: bytes) -> str:
        return self._xor(tenant, blob).decode()

    def offboard(self, tenant: str):
        """Delete the key and every copy, backups included, becomes unreadable."""
        del self.keys[tenant]
