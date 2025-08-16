import json

def send_email(event, context):
    try:
        # Parse request body
        body = json.loads(event["body"])
        receiver = body.get("receiver_email")
        subject = body.get("subject")
        body_text = body.get("body_text")

        # Validation
        if not receiver or not subject or not body_text:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Missing required fields"})
            }

        # Mock email sending (just print instead of AWS SES for offline testing)
        print(f"Sending email to {receiver}")
        print(f"Subject: {subject}")
        print(f"Body: {body_text}")

        return {
            "statusCode": 200,
            "body": json.dumps({"message": "Email sent successfully (mocked)"})
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
