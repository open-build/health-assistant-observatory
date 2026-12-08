"""Explicit server-side issue submission using ForgeAppHelp's documented protocol."""
import json
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener
from uuid import UUID

ISSUES_ENDPOINT = "https://labs.buildly.io/api/v1/issues"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def submit_issue(*, product_id, api_key, title, description, severity="low",
                 category="feature-request", opener=None):
    """Submit caller-reviewed text. Never collect context or retry automatically."""
    UUID(product_id)
    if not api_key or any(c in api_key for c in "\r\n"):
        raise ValueError("A valid server-side API key is required.")
    if not isinstance(title, str) or not title.strip() or len(title) > 200:
        raise ValueError("Title must contain 1–200 characters.")
    if not isinstance(description, str) or not description.strip() or len(description) > 10000:
        raise ValueError("Description must contain 1–10000 characters.")
    if severity not in ("low", "medium", "high", "critical"):
        raise ValueError("Unknown severity.")
    if category not in ("bug", "feature-request", "performance", "ui-ux", "other"):
        raise ValueError("Unknown category.")
    payload = dict(title=title, description=description, severity=severity, category=category)
    request = Request(ISSUES_ENDPOINT, data=json.dumps(payload).encode(), method="POST",
                      headers={"Content-Type": "application/json", "X-Product-ID": product_id,
                               "X-API-Key": api_key})
    client = opener or build_opener(NoRedirect())
    try:
        with client.open(request, timeout=15) as response:
            result = json.loads(response.read(65536))
        record = result.get("data", result)
        item_id = record.get("uuid") or record.get("id") or record.get("issueId")
        if not isinstance(item_id, (str, int)) or isinstance(item_id, bool) or not str(item_id):
            raise ValueError("Missing item ID")
        return str(item_id)
    except (HTTPError, URLError, TimeoutError, ValueError, AttributeError):
        raise RuntimeError("Product Labs submission could not be confirmed. Check the backlog before retrying.") from None
