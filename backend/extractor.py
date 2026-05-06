from pptx import Presentation
import tempfile, os, base64

def extract_ppt(file_bytes: bytes) -> list:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pptx") as tmp:
        tmp.write(file_bytes)
        tmp_path = tmp.name

    prs = Presentation(tmp_path)
    os.unlink(tmp_path)

    slides_data = []
    for slide_num, slide in enumerate(prs.slides, start=1):
        texts = []
        images = []

        for shape in slide.shapes:
            if shape.has_text_frame:
                for para in shape.text_frame.paragraphs:
                    line = para.text.strip()
                    if line:
                        texts.append(line)

            if shape.shape_type == 13:
                image = shape.image
                images.append({
                    "format": image.ext,
                    "data": base64.b64encode(image.blob).decode("utf-8")
                })

        slides_data.append({
            "slide": slide_num,
            "texts": texts,
            "images": images
        })

    return slides_data

