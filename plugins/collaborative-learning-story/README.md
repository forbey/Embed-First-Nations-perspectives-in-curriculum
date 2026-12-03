# Collaborative Learning Story Builder — ChatGPT plugin package (v1.4.0)

This package is an **OpenAI portable skills-based plugin**, adapted from the validated v1.4 source prototype. It includes the full storytelling instructions, ecological and cultural references, slide output specification, and PowerPoint build script.

It does **not** include an MCP server or pre-generated deck. Its ability to browse URLs, inspect attached course files, generate images, execute Python and return a PowerPoint depends on the tools provided by the host environment. The skill must report capability failures rather than claim an output exists.

## First local test

The enclosing ZIP has a repo-local marketplace at `.agents/plugins/marketplace.json` pointing to `plugins/collaborative-learning-story`.

1. Unzip the full bundle into a local folder on a computer running the supported **ChatGPT desktop app** or Codex environment.
2. Open that folder as a workspace/repository, or register the directory as a local marketplace using `codex plugin marketplace add /absolute/path/to/unzipped-folder` when the CLI is available.
3. Restart the ChatGPT desktop app. Open **Plugins**, select **Learning Story Builder — Local Testing**, then install **Collaborative Learning Story Builder**.
4. Start a new chat in a surface where the plugin and required tools are available. Invoke the skill explicitly: “Use Collaborative Learning Story Builder to start a story from my course outline.”
5. Exercise all four entry methods (URL, uploaded file, topic, precise concept), custom plot branches, local-wildlife verification, and PowerPoint delivery.

If a ZIP import option appears in your account, check its manifest requirements; do not assume uploading the ZIP alone installs a plugin. Local marketplace support varies by client and workspace.

## Before wider distribution

Confirm author/publisher identity, distribution rights and local cultural consultation. Test with course files, URLs and foreign locations. Verify the environment supports genuine image generation and PPTX attachment. For public publication, follow OpenAI's plugin submission rules and permissions: https://developers.openai.com/plugins/deploy/submission .

## Design constraints

The experience is **contemporary fiction**, not an authentic Aboriginal/Dreaming story or a claim to cultural authority. Never copy, imitate or derive restricted First Nations narratives or symbols; source-specific cultural materials are not bundled here. Animal and habitat choices should be geographically grounded and verified where possible.
