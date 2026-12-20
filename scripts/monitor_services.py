#!/usr/bin/env python3
import argparse
import json
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

SERVICES = {
    "mcp_health": "https://keo-knowledge-bridge.lovable.app/health",
    "assistant_support": "https://keo-gentle-support-guide.lovable.app",
    "assistant_chat": "https://keo-udvi-ebp-159.andy97422.chatgpt.site",
    "github_pack": "https://github.com/av974/KEO-UDVI-EBP-PACK",
    "github_archive": "https://github.com/av974/KEO-UDVI-EBP-ARCHIVE",
    "github_master": "https://github.com/av974/Keo-udvi-ebp",
    "github_site": "https://github.com/av974/Keo-udvi-ebp-site",
}


def check_service(name, url):
    request = Request(url, headers={"User-Agent": "keo-maintenance-monitor/1.0"}, method="GET")
    result = {"name": name, "url": url, "ok": False}
    try:
        with urlopen(request, timeout=20) as response:
            sample = response.read(65536)
            result.update(
                {
                    "ok": response.status == 200,
                    "http_status": response.status,
                    "final_url": response.geturl(),
                    "content_type": response.headers.get("Content-Type"),
                    "sample_bytes": len(sample),
                }
            )
    except HTTPError as exc:
        result.update({"http_status": exc.code, "error": "HTTP error"})
    except (URLError, TimeoutError, OSError) as exc:
        result["error"] = type(exc).__name__
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output")
    parser.add_argument("--fail-on-error", action="store_true")
    args = parser.parse_args()
    checks = [check_service(name, url) for name, url in SERVICES.items()]
    result = {
        "ok": all(check["ok"] for check in checks),
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "method": "GET",
        "checks": checks,
    }
    payload = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(payload + "\n")
    print(payload)
    if args.fail_on_error and not result["ok"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
