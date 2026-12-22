#!/usr/bin/env python3
"""Legacy plan viewer. Publication is direct via shared push.py; no PR execution."""
import argparse
import hashlib
import json
from pathlib import Path


class Blocked(Exception):
 pass


def digest(plan):
 return hashlib.sha256(json.dumps(plan,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def execute(plan):
 raise Blocked('Legacy execution is disabled. Use shared push.py for approved direct publication; no PRs.')


def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--plan',required=True)
 parser.add_argument('--approved-plan')
 args=parser.parse_args()
 if args.approved_plan is not None:parser.error('Legacy execution is disabled; use shared push.py. No PRs.')
 plan=json.loads(Path(args.plan).read_text())
 print(json.dumps(plan,ensure_ascii=False,indent=2))
 print('Plan SHA256: '+digest(plan))


if __name__=='__main__':
 main()
