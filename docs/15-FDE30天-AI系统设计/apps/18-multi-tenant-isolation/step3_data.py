"""Step 3, data: one pooled store with a partition per tenant, reached only through scoped handles."""
import hashlib
import hmac
from dataclasses import dataclass

SIGNING_KEY = b"demo-key-not-a-secret"


@dataclass(frozen=True)
class TenantContext:
    """Built once from the token. Frozen, so nothing downstream can change the tenant."""
    tenant: str
    user: str
    groups: frozenset


@dataclass(frozen=True)
class Chunk:
    tenant: str            # written with the chunk, checked again on the way out
    text: str
    group: str = "everyone"


def sign(message: str) -> str:
    return message + "." + hmac.new(SIGNING_KEY, message.encode(), hashlib.sha256).hexdigest()


def verify(token: str) -> str:
    message = token.rsplit(".", 1)[0]
    if not hmac.compare_digest(sign(message), token):
        raise PermissionError("bad signature")
    return message


def login(tenant: str, user: str, groups=("everyone",)) -> str:
    return sign(f"{tenant}|{user}|{','.join(groups)}")


def context_from(token: str) -> TenantContext:
    tenant, user, groups = verify(token).split("|")
    if not tenant:
        raise PermissionError("no tenant")
    return TenantContext(tenant, user, frozenset(groups.split(",")))


class VectorStore:
    def __init__(self):
        self._partitions = {}
        self.index_version = 1

    def add(self, chunk: Chunk):
        self._partitions.setdefault(chunk.tenant, []).append(chunk)
        self.index_version += 1

    def scoped(self, ctx: TenantContext) -> "ScopedSearch":
        """The only handle application code gets."""
        return ScopedSearch(self, ctx)


class ScopedSearch:
    def __init__(self, store, ctx):
        self._store, self._ctx = store, ctx

    def search(self, question: str, top: int = 3) -> list:
        """No tenant argument: this handle can only address its own partition."""
        words = set(question.lower().replace("?", "").split())
        allowed = [c for c in self._store._partitions.get(self._ctx.tenant, [])
                   if c.group in self._ctx.groups]            # permissions inside the tenant
        scored = [(len(words & set(c.text.lower().split())), c) for c in allowed]
        ranked = sorted((s for s in scored if s[0]), key=lambda s: -s[0])
        return [c for _, c in ranked[:top]]


def sample_store() -> VectorStore:
    store = VectorStore()
    store.add(Chunk("acme", "The launch date for project Falcon is 3 May"))
    store.add(Chunk("acme", "Salary bands for project staff are confidential", group="hr"))
    store.add(Chunk("globex", "The launch date for project Heron is 9 June"))
    return store
