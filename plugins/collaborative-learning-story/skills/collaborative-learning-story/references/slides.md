# Output contract — Four images, three lecturer note fields per slide

**Exactly four 16:9 PowerPoint slides**, in story order. Each slide must contain exactly one edge-to-edge image with no headings, captions, labels, text boxes, numbers or other visual overlays. No title slide.

**Native PowerPoint speaker notes on EACH slide** must contain:

**Story — Read aloud**: the corresponding section of the complete, explicitly approved story, preserved in sequence, with no invented plot points.

**Educational connection**: 1–3 sentences connecting the scene's *concrete events* to the chosen lecturer construct and wider significance (e.g. a SQL WHERE filtering scene can connect to narrowing records using criteria). This is explanation for the lecturer, not narrative text for students.

**Optional follow-up**: one short relevant question, optional for lecturer to use after telling the story. It may include technical terminology because it is not visible on the slide.

The images must depict precise story moments, keep recurring animals and landscape visually consistent. Reuse an explicit compact character bible (species, markings, colours, size and other distinguishing features) in every illustration prompt, and do not accidentally replace characters between scenes. Images should reflect the lecturer-selected setting, including locally appropriate fauna when chosen; they must be original contemporary fiction and never mimic Indigenous cultural art styles, ceremonial elements or restricted symbols. Get appropriate rights for image assets. Narration is in notes, never embedded into the images.

Use `scripts/build_powerpoint.py` to build a PPTX from JSON and images. It uses `python-pptx` and `Pillow`, and can be called as:

`python scripts/build_powerpoint.py --input examples/scene-data.example.json --output output/story.pptx`

Replace example `image_path` placeholders with four actual local 16:9 illustrations before building. Do not use downloaded or culturally protected reference stories as image-generation source material.

Validate: exactly four slides; each has one picture shape covering slide bounds and no text shapes; each has native notes containing the three titled sections; the `.pptx` reopens successfully. Notes are visible to lecturer in PowerPoint's Notes/Presenter View, provided Presenter View is configured correctly.

## Mandatory final delivery check and handoff
Do not report success on the basis of attempted image generation or a planned output filename. Check that the saved PPTX exists, reopens, contains four full-slide image-only slides, and each native notes page has nonempty scene-specific story, connection and question sections. Make sure the concatenated story passages reproduce the approved narrative in order. Verify the exact output path before linking.

**Artifact publication test (distinct from PPTX validation):** Ensure the verified file is copied or uploaded to the host's genuine user-accessible output location. For ChatGPT sandbox downloads, use the actual `/mnt/data/<filename>.pptx` file (not an internal temporary path), confirm the same path exists and can be read, then publish a visible Markdown link with the corresponding `sandbox:/mnt/data/<filename>.pptx` destination. For other hosts, follow their documented file-attachment mechanism and confirm it succeeded. No file-path guessing, stale links, unverified upload claims or source-ZIP substitution. Do not claim to have tested a user's download click or app UI unless the host allows such a test. If the verified file cannot be made downloadable, disclose that separately and do not claim successful delivery.

**Attachment-first delivery:** When the host supports genuine conversation file attachments or file-artifact publication, publish the actual verified PPTX that way and confirm host success before saying it was attached. An automatically created filesystem file or Markdown link does not prove an attachment card appeared. If the host does not support confirmed attachments, do not fake a card or button: use the direct-link fallback. **Always place a separate, descriptive, verified direct-download link on its own line near the start of the final response** (ChatGPT: actual `sandbox:/mnt/data/<exact-filename>.pptx` target, after verifying that exact file). Never claim that the user clicked/downloaded the file or that their UI visibly rendered a card unless this was verifiable.

After a successful check, the response to the lecturer **must** contain: (1) story title, course and concept; (2) a genuine attachment when supported and confirmed, plus an explicit verified PPTX download link in all cases; (3) four text-free illustrated slides and the three native note sections; (4) a brief note that notes/slide elements can be edited but individual image artwork is not editable; and (5) a practical reference to Presenter View/Notes pane. Report limitations accurately if the host cannot confirm attachment publication. Include a short story-specific sentence. **Never finish with only a download link.**

If any check fails, distinguish completed assets from the missing or unverified presentation. Do not claim successful delivery or verification.
