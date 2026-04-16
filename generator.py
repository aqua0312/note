from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor


def generate_pptx(slides: list[dict], output_path: str):
    prs = Presentation()

    for i, slide_data in enumerate(slides):
        title = slide_data.get("title", "")
        bullets = slide_data.get("bullets", [])

        if i == 0:
            _add_title_slide(prs, title, bullets)
        else:
            _add_content_slide(prs, title, bullets)

    prs.save(output_path)


def _add_title_slide(prs: Presentation, title: str, bullets: list[str]):
    layout = prs.slide_layouts[0]  # Title Slide
    slide = prs.slides.add_slide(layout)

    slide.shapes.title.text = title

    subtitle_placeholder = slide.placeholders[1]
    subtitle_placeholder.text = "\n".join(bullets)


def _add_content_slide(prs: Presentation, title: str, bullets: list[str]):
    layout = prs.slide_layouts[1]  # Title and Content
    slide = prs.slides.add_slide(layout)

    slide.shapes.title.text = title

    tf = slide.placeholders[1].text_frame
    tf.clear()

    for i, bullet in enumerate(bullets):
        if i == 0:
            tf.paragraphs[0].text = bullet
            tf.paragraphs[0].level = 0
        else:
            p = tf.add_paragraph()
            p.text = bullet
            p.level = 0
