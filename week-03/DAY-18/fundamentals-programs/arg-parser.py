import argparse

parser = argparse.ArgumentParser(
description="My First Python CLI Tool"
)

parser.add_argument(
    "--name",
    required=True,
    help="Enter your name"
)

args = parser.parse_args()

print(f"Hello, {args.name}!")
