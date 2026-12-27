"""Step 6, failure modes: wrong room, stale cache, and "it said something else last week"."""
from step3_data import ACCESS, SLACK_TO_LOGIN
from step4_request_path import answer, make_plan, resolve

DEFINITIONS_VERSION = "2026-12-01"


def scope(slack_user: str) -> frozenset:
    login = SLACK_TO_LOGIN.get(slack_user)
    return frozenset(region for who, region in ACCESS if who == login)


class Assistant:
    def __init__(self, warehouse):
        self.warehouse = warehouse
        self.cache = {}
        self.log = []          # enough to replay any answer

    def ask(self, slack_user: str, question: str, in_channel: bool = False) -> dict:
        query, stop = resolve(make_plan(question))
        # Keyed by what was asked for AND what the asker may see, never by the words alone.
        key = None if stop else (repr(query), scope(slack_user), self.warehouse.loaded_through)
        reply = self.cache.get(key) if key else None
        if reply is None:
            reply = answer(self.warehouse, slack_user, question)
            if key and reply.kind == "answer":
                self.cache[key] = reply
        self.log.append({"question": question, "query": reply.query, "sql": reply.sql,
                         "definitions": DEFINITIONS_VERSION, "data_through": str(self.warehouse.loaded_through)})
        # In a channel, only the person who asked sees the numbers.
        return {"reply": reply, "visible_to": slack_user if in_channel else "direct message"}
