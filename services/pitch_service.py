def generate_pitch(data: dict) -> dict:
    """Return a short pitch based on product and audience."""
    product = data.get('product', 'Your Product')
    benefit = data.get('benefit', 'saves time and money')
    audience = data.get('audience', 'customers')

    elevator = f"{product} helps {audience} by {benefit}."
    one_liner = f"Try {product} — {benefit} for {audience}."

    return {
        "elevator": elevator,
        "one_liner": one_liner
    }
