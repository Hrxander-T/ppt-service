import zipfile, io, base64

def build_zip(slides: list) -> bytes:
    buffer = io.BytesIO()

    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as zf:
        all_text = []

        for slide in slides:
            slide_num = slide["slide"]

            # Write per-slide text file
            if slide["texts"]:
                text_content = "\n".join(slide["texts"])
                zf.writestr(f"slide_{slide_num}/text.txt", text_content)
                all_text.append(f"--- Slide {slide_num} ---\n{text_content}")

            # Write images
            for idx, img in enumerate(slide["images"], start=1):
                img_bytes = base64.b64decode(img["data"])
                zf.writestr(f"slide_{slide_num}/image_{idx}.{img['format']}", img_bytes)

        # Write combined text file at root
        if all_text:
            zf.writestr("all_text.txt", "\n\n".join(all_text))

    buffer.seek(0)
    return buffer.read()
