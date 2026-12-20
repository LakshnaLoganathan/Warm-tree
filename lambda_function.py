import json, os
from datetime import datetime, timezone

import boto3
from botocore.exceptions import ClientError

table = boto3.resource("dynamodb").Table(os.environ["TABLE_NAME"])
sns = boto3.client("sns")
TOPIC_ARN = os.environ.get("TOPIC_ARN", "")
VOLUNTEER_PIN = os.environ.get("VOLUNTEER_PIN", "")

# Made-up sample data. Never store real names, phones or addresses here.
SAMPLE = [("c1", "Warm blanket", "Child, age 8"), ("c2", "Woollen sweater", "Woman, 60s"),
          ("c3", "Socks and cap", "Boy, age 6"), ("c4", "Warm blanket", "Man, 70s"),
          ("c5", "Jacket", "Girl, age 12"), ("c6", "Shawl", "Woman, 70s"),
          ("c7", "Blanket", "Family of 4"), ("c8", "Sweater", "Boy, age 10")]

# Volunteer steps: action -> (status it needs now, status it moves to)
STEPS = {"collect": ("pledged", "collected"), "deliver": ("collected", "delivered")}


def reply(code, body):
    return {"statusCode": code, "body": json.dumps(body), "headers": {
        "Content-Type": "application/json",
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Headers": "*",
        "Access-Control-Allow-Methods": "POST,OPTIONS"}}


def get_all():
    items = table.scan()["Items"]
    if not items:  # first run: fill the tree with sample charms
        for cid, need, who in SAMPLE:
            table.put_item(Item={"id": cid, "need": need, "who": who, "status": "open"})
        items = table.scan()["Items"]
    return items


def change_status(cid, needs, becomes, extra=None, unclaimed_only=False):
    """Update one charm, but only if it is currently in the status `needs`."""
    sets, vals, names = ["#s = :new"], {":new": becomes, ":need": needs}, {"#s": "status"}
    for k, v in (extra or {}).items():
        # "#name" placeholders are needed because words like "item" are reserved in DynamoDB
        sets.append(f"#{k} = :{k}")
        names[f"#{k}"] = k
        vals[f":{k}"] = v
    try:
        table.update_item(Key={"id": cid}, UpdateExpression="SET " + ", ".join(sets),
                          ConditionExpression="#s = :need" + (" AND attribute_not_exists(#volunteer)" if unclaimed_only else ""),
                          ExpressionAttributeNames=names,
                          ExpressionAttributeValues=vals)
        return True
    except ClientError as e:
        if e.response["Error"]["Code"] == "ConditionalCheckFailedException":
            return False
        raise


def lambda_handler(event, context):
    if event["requestContext"]["http"]["method"] == "OPTIONS":
        return reply(200, {})
    try:
        data = json.loads(event.get("body") or "{}")
    except ValueError:
        return reply(400, {"error": "Bad request"})
    action, cid = data.get("action"), data.get("id")

    if action == "list":
        return reply(200, {"charms": get_all()})

    if action == "pledge":
        donor, item = str(data.get("donor", "")).strip()[:60], str(data.get("item", "")).strip()[:100]
        if not cid or not donor:
            return reply(400, {"error": "Please enter your name"})
        # The condition inside change_status stops two donors taking the same charm
        if not change_status(cid, "open", "pledged", {"donor": donor, "item": item,
                             "pledgedAt": datetime.now(timezone.utc).isoformat()}):
            return reply(409, {"error": "Someone already pledged this charm"})
        if TOPIC_ARN:
            sns.publish(TopicArn=TOPIC_ARN, Subject=f"Warm Tree: new pledge for charm {cid}",
                        Message=f"{donor} will bring: {item}\nCharm: {cid}\nPlease collect it and stick the label on.")
        return reply(200, {"ok": True})

    if action == "claim":
        if not VOLUNTEER_PIN or data.get("pin") != VOLUNTEER_PIN:
            return reply(403, {"error": "Wrong volunteer PIN"})
        who = str(data.get("volunteer", "")).strip()[:60]
        if not who:
            return reply(400, {"error": "Please enter your name"})
        # Works only if the charm is pledged and nobody has claimed the pickup yet
        if not change_status(cid, "pledged", "pledged", {"volunteer": who,
                             "claimedAt": datetime.now(timezone.utc).isoformat()}, True):
            return reply(409, {"error": "Another volunteer already claimed this pickup"})
        if TOPIC_ARN:
            sns.publish(TopicArn=TOPIC_ARN, Subject=f"Warm Tree: pickup for charm {cid} claimed",
                        Message=f"{who} is collecting the item for charm {cid}. No one else needs to go.")
        return reply(200, {"ok": True})

    if action in STEPS:
        if not VOLUNTEER_PIN or data.get("pin") != VOLUNTEER_PIN:
            return reply(403, {"error": "Wrong volunteer PIN"})
        if not change_status(cid, *STEPS[action]):
            return reply(409, {"error": "This charm is not ready for that step"})
        return reply(200, {"ok": True})

    return reply(400, {"error": "Unknown action"})
