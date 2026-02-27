import argparse
import json
import os
import sys
import requests


def build_payload(args):
    payload = {}

    if args.user:
        payload["username"] = args.user

    if args.embed:
        embed = {}
        if args.title:
            embed["title"] = args.title
        if args.description:
            embed["description"] = args.description
        if args.color is not None:
            embed["color"] = args.color
        if args.url:
            embed["url"] = args.url
        if args.footer:
            embed["footer"] = {"text": args.footer}
        if args.thumbnail:
            embed["thumbnail"] = {"url": args.thumbnail}
        if args.image:
            embed["image"] = {"url": args.image}
        if args.author:
            embed["author"] = {"name": args.author}
        if args.field:
            fields = []
            for f in args.field:
                parts = f.split("=", 1)
                if len(parts) == 2:
                    fields.append({"name": parts[0], "value": parts[1], "inline": True})
            embed["fields"] = fields

        payload["embeds"] = [embed]

        if args.message:
            payload["content"] = args.message
    else:
        payload["content"] = args.message or "Job done!"

    return payload


def send(webhook_url, payload):
    response = requests.post(webhook_url, json=payload)
    if response.status_code == 204:
        print("Notification sent.")
    else:
        print(f"Failed ({response.status_code}): {response.text}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        prog="jobdone",
        description="Send Discord webhook notifications.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""examples:
  jobdone                                 Send default "Job done!" message
  jobdone "Baseline finished"             Send a custom message
  jobdone -user "Experiment Bot"          Override webhook display name
  jobdone -embed -title "Results"         Send an embed with a title
  jobdone -embed -field Accuracy=72%%      Add an inline field to the embed
  jobdone -embed -title "Run 1" -field Accuracy=72%% -field Duration=14min -footer "temp=0.3"
"""
    )

    parser.add_argument("message", nargs="?", default=None,
                        help="Message content (default: \"Job done!\")")
    parser.add_argument("-u", "-user", dest="user", type=str, default=None,
                        help="Override webhook display name")

    embed_group = parser.add_argument_group("embed options")
    embed_group.add_argument("-e", "-embed", dest="embed", action="store_true",
                             help="Send as a rich embed")
    embed_group.add_argument("-t", "-title", dest="title", type=str, default=None,
                             help="Embed title")
    embed_group.add_argument("-d", "-description", dest="description", type=str, default=None,
                             help="Embed description")
    embed_group.add_argument("-c", "-color", dest="color", type=int, default=None,
                             help="Embed color (decimal integer)")
    embed_group.add_argument("-l", "-url", dest="url", type=str, default=None,
                             help="Embed title hyperlink")
    embed_group.add_argument("-f", "-footer", dest="footer", type=str, default=None,
                             help="Embed footer text")
    embed_group.add_argument("-th", "-thumbnail", dest="thumbnail", type=str, default=None,
                             help="Embed thumbnail URL")
    embed_group.add_argument("-i", "-image", dest="image", type=str, default=None,
                             help="Embed image URL")
    embed_group.add_argument("-a", "-author", dest="author", type=str, default=None,
                             help="Embed author name")
    embed_group.add_argument("-F", "-field", dest="field", action="append", default=None,
                             help="Embed field as Name=Value (repeatable)")

    args = parser.parse_args()

    # Load webhook URL from .env file in the project directory
    env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    webhook_url = None
    if os.path.exists(env_path):
        with open(env_path, "r") as f:
            for line in f:
                line = line.strip()
                if line.startswith("DISCORD_WEBHOOK_URL="):
                    webhook_url = line.split("=", 1)[1].strip().strip('"').strip("'")
                    break

    if not webhook_url:
        webhook_url = os.environ.get("DISCORD_WEBHOOK_URL")

    if not webhook_url:
        print("Error: DISCORD_WEBHOOK_URL not found in .env file or environment.")
        sys.exit(1)

    payload = build_payload(args)
    send(webhook_url, payload)


if __name__ == "__main__":
    main()
