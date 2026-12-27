"""Step 6, failure modes: runaway loops, a dependency that is down, a broken tool."""
from step4_request_path import Gateway, Refused

CALL_BUDGET = 20            # tool calls per session
ERRORS_BEFORE_OFF = 3


class Session:
    """One agent session. Wraps the gateway with the limits that protect services."""
    def __init__(self, gateway: Gateway, user, agent, budget=CALL_BUDGET):
        self.gateway, self.user, self.agent = gateway, user, agent
        self.budget, self.used = budget, 0
        self.errors = {}

    def call(self, name, args, **kwargs) -> dict:
        if self.used >= self.budget:
            raise Refused("session call budget is used up")
        self.used += 1
        try:
            return self.gateway.call(name, args, self.user, self.agent, **kwargs)
        except ConnectionError as error:      # policy engine or identity provider is down
            raise Refused(f"gateway fails closed: {error}") from error
        except (KeyError, TimeoutError) as error:
            # A stale definition or a sick service: after repeated errors, switch the tool off.
            self.errors[name] = self.errors.get(name, 0) + 1
            if self.errors[name] >= ERRORS_BEFORE_OFF:
                self.gateway.registry.tools[name].status = "disabled"
            raise Refused(f"service error: {error!r}") from error


class NoIdentityProvider(Gateway):
    def exchange_token(self, user, agent, name):
        raise ConnectionError("identity provider unreachable")
