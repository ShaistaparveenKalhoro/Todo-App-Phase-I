#!/usr/bin/env python3
import json
import os
import sys
import argparse
from pathlib import Path

def create_new_feature(description, number, short_name, json_output=False):
    # Create branch name
    branch_name = f"{number}-{short_name}"

    # Create specs directory if it doesn't exist
    specs_dir = Path("specs")
    specs_dir.mkdir(exist_ok=True)

    # Create feature directory
    feature_dir = specs_dir / branch_name
    feature_dir.mkdir(exist_ok=True)

    # Create spec file
    spec_file = feature_dir / "spec.md"
    if not spec_file.exists():
        # Create a basic spec file template
        spec_content = f"""# {branch_name} Specification

## Feature Description

{description}

## User Scenarios & Testing

## Functional Requirements

## Success Criteria

## Assumptions

## Dependencies

## Key Entities

"""
        spec_file.write_text(spec_content)

    if json_output:
        result = {
            "BRANCH_NAME": branch_name,
            "SPEC_FILE": str(spec_file)
        }
        print(json.dumps(result))
    else:
        print(f"Created branch: {branch_name}")
        print(f"Spec file: {spec_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--number", type=int, required=True)
    parser.add_argument("--short-name", required=True)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("description", nargs="*", help="Feature description")

    args = parser.parse_args()

    description = " ".join(args.description) if args.description else ""

    create_new_feature(description, args.number, args.short_name, args.json)