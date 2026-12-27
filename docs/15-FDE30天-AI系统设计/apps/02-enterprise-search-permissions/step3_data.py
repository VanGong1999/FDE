"""Step 3, data: sources, access lists, and the index copy that has to stay in sync.

`Sources` is the truth (SharePoint, file shares, wiki, deal rooms). `Index` is our
copy in sqlite. Groups are stored as groups, and a permission change rewrites only
access rows, never the text.
"""
import sqlite3
from dataclasses import dataclass, replace

EVERYONE = "all-staff"


@dataclass(frozen=True)
class Folder:
    allow: frozenset
    deny: frozenset = frozenset()


@dataclass(frozen=True)
class Document:
    id: str
    source: str
    title: str
    text: str
    folder: str
    extra_allow: frozenset = frozenset()


def g(*names):
    return frozenset(names)


FOLDERS = {
    "wiki": Folder(g(EVERYONE)),
    "policies": Folder(g(EVERYONE)),
    "deals/falcon": Folder(g("deal-falcon", "compliance"), deny=g("trading")),
    "hr/reviews": Folder(g("hr")),
}

DOCUMENTS = [
    Document("P-1", "wiki", "Gifts from clients",
             "Staff may accept gifts from clients worth up to 50 dollars. "
             "Larger gifts must be declined and reported.", "policies"),
    Document("P-2", "wiki", "Travel policy",
             "Book travel through the internal portal. Economy class for flights under six hours.", "wiki"),
    Document("D-1", "dealrooms", "Project Falcon memo",
             "Project Falcon offer price is 41.75 dollars per share.", "deals/falcon"),
    Document("H-1", "sharepoint", "Performance review: J. Doe",
             "J. Doe performance review rating is 2 of 5.", "hr/reviews"),
    Document("S-1", "sharepoint", "Old salary bands",
             "Salary bands for branch managers, uploaded years ago.", "wiki"),
]

# Group -> the groups it belongs to. Users -> the groups they are in directly.
PARENT_GROUPS = {"deal-falcon": g("advisory"), "advisory": g(EVERYONE), "trading": g(EVERYONE),
                 "hr": g(EVERYONE), "compliance": g(EVERYONE), "branch": g(EVERYONE)}
USERS = {"asha": g("deal-falcon"), "tom": g("trading"), "bea": g("branch"),
         "hana": g("hr"), "max": g("deal-falcon", "trading")}


class IdentityDown(Exception):
    pass


class Identity:
    """The identity provider. It resolves nested groups into one flat set."""

    def __init__(self):
        self.users = dict(USERS)
        self.up = True

    def expand(self, user: str) -> frozenset:
        if not self.up:
            raise IdentityDown()
        return self.resolve(user)

    def resolve(self, user: str) -> frozenset:
        """Flatten nested groups. Source systems do this themselves, even when our lookup is down."""
        found, todo = set(), list(self.users.get(user, ()))
        while todo:
            group = todo.pop()
            if group not in found:
                found.add(group)
                todo.extend(PARENT_GROUPS.get(group, ()))
        return frozenset(found)


class Sources:
    """The source systems. Whatever they say about access is the truth."""

    def __init__(self, identity: Identity):
        self.identity = identity
        self.folders = dict(FOLDERS)
        self.docs = {d.id: d for d in DOCUMENTS}

    def effective_acl(self, doc_id: str):
        """Folder permissions flow down to files. Denies are kept separately and win."""
        doc = self.docs[doc_id]
        folder = self.folders[doc.folder]
        return folder.allow | doc.extra_allow, folder.deny

    def can_open(self, user: str, doc_id: str) -> bool:
        if doc_id not in self.docs:
            return False
        groups = self.identity.resolve(user)
        allow, deny = self.effective_acl(doc_id)
        return bool(groups & allow) and not groups & deny

    def set_folder(self, name: str, **changes) -> list:
        """Change a folder's permissions and return the ids of every document affected."""
        self.folders[name] = replace(self.folders[name], **changes)
        return [d.id for d in self.docs.values() if d.folder == name]


class Index:
    def __init__(self, sources: Sources):
        self.sources = sources
        self.db = sqlite3.connect(":memory:")
        self.db.executescript(
            "CREATE TABLE chunks(doc_id TEXT PRIMARY KEY, source TEXT, title TEXT, text TEXT);"
            "CREATE TABLE acl(doc_id TEXT, grp TEXT, effect TEXT);")
        for doc in sources.docs.values():
            self.db.execute("INSERT INTO chunks VALUES (?,?,?,?)", (doc.id, doc.source, doc.title, doc.text))
            self.sync_acl(doc.id)

    def sync_acl(self, doc_id: str):
        """Apply one permission change by document id. No text is re-processed."""
        allow, deny = self.sources.effective_acl(doc_id)
        self.db.execute("DELETE FROM acl WHERE doc_id=?", (doc_id,))
        rows = [(doc_id, x, "allow") for x in allow] + [(doc_id, x, "deny") for x in deny]
        self.db.executemany("INSERT INTO acl VALUES (?,?,?)", rows)

    def allows(self, groups, doc_id: str) -> bool:
        effects = {e for grp, e in self.db.execute("SELECT grp, effect FROM acl WHERE doc_id=?", (doc_id,))
                   if grp in groups}
        return "allow" in effects and "deny" not in effects
