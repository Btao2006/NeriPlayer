#!/usr/bin/env python3
"""Dynamically change only applicationId for CI builds. Idempotent."""
import re, sys, pathlib
BLOCKED = {"com.spotify.music","com.netease.cloudmusic","cn.kuwo.player","com.tencent.qqmusic","com.apple.android.music"}
def main():
    if len(sys.argv)!=2: sys.exit("usage: patch_app_id.py <package>")
    pkg=sys.argv[1].strip()
    if not re.fullmatch(r"[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+", pkg): sys.exit(f"invalid package: {pkg}")
    if pkg in BLOCKED: sys.exit("refusing to impersonate a well-known third-party app package")
    p=pathlib.Path("app/build.gradle.kts"); s=p.read_text()
    new,n=re.subn(r'(?m)^(\s*applicationId\s*=\s*")[^"]+(")', rf'\g<1>{pkg}\g<2>', s, count=1)
    if n!=1: sys.exit("applicationId not found exactly once")
    if new!=s: p.write_text(new)
    print(f"applicationId -> {pkg} (namespace unchanged)")
if __name__=="__main__": main()
