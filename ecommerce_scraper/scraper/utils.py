from config import DEFAULT_URLS

def generate_url(platform, product_id, custom_url=None):

    if custom_url and str(custom_url).strip() != "":
        template = custom_url
    else:
        template = DEFAULT_URLS[platform]

    return template.replace("{id}", product_id)