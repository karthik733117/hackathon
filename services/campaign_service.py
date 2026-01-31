def generate_campaign(data: dict) -> dict:
    """Return a simple campaign object based on the input data.

    Expected input example:
    {
        "product": "Product name",
        "audience": "SMB",
        "tone": "friendly"
    }
    """
    product = data.get('product', 'Your Product')
    audience = data.get('audience', 'customers')
    tone = data.get('tone', 'professional')

    subject = f"Introducing {product} to {audience}"
    body = (
        f"Hi {audience},\n\nWe're excited to introduce {product}. "
        f"This solution helps you save time and scale.\n\n" 
        f"Best regards,\nThe Team ({tone} tone)"
    )

    return {
        "subject": subject,
        "body": body,
        "audience": audience
    }
