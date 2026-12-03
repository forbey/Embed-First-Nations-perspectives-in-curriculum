#!/usr/bin/env python3
"""Create four image-only slides with story + pedagogy in native speaker notes."""
import argparse
import json
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.util import Inches
from pptx.enum.shapes import MSO_SHAPE_TYPE


def build(input_path: Path, output_path: Path):
    data = json.loads(input_path.read_text(encoding="utf-8"))
    scenes = data.get("scenes")
    if not isinstance(scenes, list) or len(scenes) != 4:
        raise ValueError("Input must contain exactly four scenes")
    p = Presentation()
    p.slide_width, p.slide_height = Inches(13.333333), Inches(7.5)
    p.core_properties.title = data.get("title", "Collaborative Learning Story")
    p.core_properties.subject = data.get("learning_focus", "Educational storytelling")
    blank = p.slide_layouts[6]
    for i, scene in enumerate(scenes, 1):
        required = ("image_path", "story", "educational_connection", "optional_question")
        if any(not isinstance(scene.get(k), str) or not scene[k].strip() for k in required):
            raise ValueError(f"Scene {i} requires nonempty fields: {', '.join(required)}")
        img = Path(scene["image_path"])
        if not img.is_absolute():
            img = (input_path.parent / img).resolve()
        if not img.exists():
            raise FileNotFoundError(f"Scene {i} image not found: {img}")
        with Image.open(img) as im:
            ratio = im.width / im.height
        if not 1.72 <= ratio <= 1.83:
            raise ValueError(f"Scene {i} image should be approximately 16:9, not {ratio:.3f}")
        slide = p.slides.add_slide(blank)
        slide.shapes.add_picture(str(img), 0, 0, width=p.slide_width, height=p.slide_height)
        notes = slide.notes_slide.notes_text_frame
        notes.text = (f"Story — Read aloud\n{scene['story'].strip()}\n\n"
                      f"Educational connection\n{scene['educational_connection'].strip()}\n\n"
                      f"Optional follow-up\n{scene['optional_question'].strip()}")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    p.save(str(output_path))
    check = Presentation(str(output_path))
    if not output_path.is_file() or output_path.stat().st_size == 0:
        raise ValueError("Saved PowerPoint is missing or empty")
    if len(check.slides) != 4:
        raise ValueError(f"Expected 4 slides, found {len(check.slides)}")
    headings = ("Story — Read aloud", "Educational connection", "Optional follow-up")
    for i, sl in enumerate(check.slides, 1):
        if len(sl.shapes) != 1 or sl.shapes[0].shape_type != MSO_SHAPE_TYPE.PICTURE:
            raise ValueError(f"Slide {i}: expected exactly one image and no visible text/shapes")
        sh = sl.shapes[0]
        if (sh.left, sh.top, sh.width, sh.height) != (0, 0, check.slide_width, check.slide_height):
            raise ValueError(f"Slide {i}: image does not cover the whole slide")
        if not sl.has_notes_slide:
            raise ValueError(f"Slide {i}: native speaker notes are missing")
        nt = sl.notes_slide.notes_text_frame.text
        positions = [nt.find(h) for h in headings]
        if any(pos < 0 for pos in positions) or positions != sorted(positions):
            raise ValueError(f"Slide {i}: speaker-note headings are missing or out of order")
        values = [nt[positions[j] + len(h):positions[j+1] if j+1 < len(headings) else len(nt)].strip()
                  for j, h in enumerate(headings)]
        if any(not value for value in values):
            raise ValueError(f"Slide {i}: a speaker-note section is empty")
    return output_path


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    print(f"Created and verified: {build(args.input, args.output)}")
