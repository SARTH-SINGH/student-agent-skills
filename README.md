# Student Agent Skills

Five small, plain-text skills that help students study and share their work with an AI agent.

| Skill | What it does |
| --- | --- |
| [dsa-tutor](skills/dsa-tutor/SKILL.md) | Hint-first help with data structures and algorithms |
| [notes-maker](skills/notes-maker/SKILL.md) | Revision notes with self-test questions |
| [resume-checker](skills/resume-checker/SKILL.md) | Honest resume feedback |
| [linkedin-post](skills/linkedin-post/SKILL.md) | Project and achievement posts |
| [github-readme](skills/github-readme/SKILL.md) | Clear project READMEs |

## Use

1. Clone or download this repository.
2. Copy a folder from `skills/` into your agent's skills directory (see your agent's documentation). If it has no skill support, paste the `SKILL.md` text into the chat.
3. Ask for what you need, for example: "Give me a hint for the two-sum problem."

Each skill has steps, an example and safety rules. The rules guide an agent but cannot force it to follow them, so check its output.

## Test

Needs Python 3.8 or newer and no extra packages.

    python -m unittest discover -s tests -v

The tests check the structure of every skill, the README links and the DSA code example. They do not measure how well a particular agent follows the skills.

## Contribute

Add `skills/<name>/SKILL.md` with `name` and `description` frontmatter and the `Steps`, `Example` and `Safety` sections, then run the tests.

## License

[MIT](LICENSE)
