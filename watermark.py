def watermark_data(data, watermark="CoffreFort"):
    """
    Add a simple watermark to binary data by prepending a marker.
    For text data, this is visible; for binary, it's metadata.
    """
    marker = f"<!-- WATERMARK: {watermark} -->".encode()
    return marker + data

def remove_watermark(data):
    """
    Remove watermark if present.
    """
    marker = b"<!-- WATERMARK: CoffreFort -->"
    if data.startswith(marker):
        return data[len(marker):]
    return data