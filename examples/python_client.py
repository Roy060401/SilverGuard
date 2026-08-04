#!/usr/bin/env python3
"""Minimal client for the controlled SilverGuard OCR API."""

from __future__ import annotations

import json
import mimetypes
import os
import ssl
import sys
import urllib.error
import urllib.request
import uuid
from pathlib import Path

import certifi


def build_multipart(image_path: Path) -> tuple[bytes, str]:
    boundary = f"----silverguard-{uuid.uuid4().hex}"
    content_type = mimetypes.guess_type(image_path.name)[0] or "application/octet-stream"
    body = bytearray()
    body.extend(f"--{boundary}\r\n".encode())
    body.extend(
        (
            f'Content-Disposition: form-data; name="image"; filename="{image_path.name}"\r\n'
            f"Content-Type: {content_type}\r\n\r\n"
        ).encode()
    )
    body.extend(image_path.read_bytes())
    body.extend(f"\r\n--{boundary}--\r\n".encode())
    return bytes(body), boundary


def main() -> int:
    if len(sys.argv) != 2:
        print(f"Usage: {Path(sys.argv[0]).name} /path/to/image.jpg", file=sys.stderr)
        return 2

    base_url = os.environ.get("SILVERGUARD_API_BASE_URL", "").rstrip("/")
    api_key = os.environ.get("SILVERGUARD_API_KEY", "")
    if not base_url or not api_key:
        print("Set SILVERGUARD_API_BASE_URL and SILVERGUARD_API_KEY first.", file=sys.stderr)
        return 2

    image_path = Path(sys.argv[1]).expanduser().resolve()
    if not image_path.is_file():
        print(f"Image not found: {image_path}", file=sys.stderr)
        return 2

    body, boundary = build_multipart(image_path)
    request = urllib.request.Request(
        f"{base_url}/v1/recognize/blood-pressure",
        data=body,
        method="POST",
        headers={
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "X-API-Key": api_key,
        },
    )
    try:
        tls_context = ssl.create_default_context(cafile=certifi.where())
        with urllib.request.urlopen(request, timeout=30, context=tls_context) as response:
            print(json.dumps(json.load(response), ensure_ascii=False, indent=2))
            return 0
    except urllib.error.HTTPError as exc:
        print(f"HTTP {exc.code}: {exc.read().decode(errors='replace')}", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"Request failed: {exc.reason}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
