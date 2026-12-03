"""Convert the user-supplied DNG into a metadata-free web asset."""
import sys
from pathlib import Path
from io import BytesIO
import rawpy
from PIL import Image, ImageOps

source = Path(sys.argv[1])
with rawpy.imread(str(source)) as raw:
    try:
        thumb = raw.extract_thumb()
        image = Image.open(BytesIO(thumb.data)) if thumb.format == rawpy.ThumbFormat.JPEG else Image.fromarray(thumb.data)
        image = ImageOps.exif_transpose(image).convert('RGB')
    except (rawpy.LibRawNoThumbnailError, rawpy.LibRawUnsupportedThumbnailError):
        image = Image.fromarray(raw.postprocess(use_camera_wb=True))
    image.thumbnail((960, 1200))
    clean = Image.new('RGB', image.size)
    clean.paste(image)
    target = Path('src/assets/arsen.webp')
    target.parent.mkdir(exist_ok=True)
    clean.save(target, 'WEBP', quality=85, method=6)
    with Image.open(target) as check:
        assert not check.getexif() and not check.info.get('xmp')
        print(f'{target}: {check.size}, {target.stat().st_size} bytes; no EXIF/XMP')
