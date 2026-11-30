# Adding a skill

1. Copy `templates/skill/` to `skills/<skill-name>/`. Use a short, lowercase, hyphenated name that matches the comment keyword where possible.
2. In `SKILL.md`, set `name:` to the folder name and write the `description:`.
3. In the skill's `README.md`, replace `skill-name` and the placeholders. Add a preview image at `examples/preview.png`.
4. Add a row to the skills table in the root `README.md`.
5. Optional: if the skill has extra downloads, add a `release-assets.sh` that writes them to the folder passed as `$1`.
6. Commit, then release: `git tag v2.x.0` and `git push --tags`. The workflow packages every skill.
7. DM link for the "comment the word" post: `https://github.com/joelkleber/ai-marketing-skills/tree/main/skills/<skill-name>`
