# Contributing

Thanks for considering a contribution to student-agent-skills. This is a small collection of plain-text AI agent skills for students. Useful, honest improvements are welcome; please do not add spam, star-begging, or inflated claims.

## Good ways to help

- Improve the clarity, accuracy, or safety of an existing skill in `skills/`.
- Add a worked example showing an input and the expected style of output.
- Report a skill that gives misleading, unsafe, or unhelpful advice.
- Suggest a new student-focused skill, with a concrete use case.

## Before you start

- Check the open issues. Issues labelled `good first issue` are a friendly place to begin.
- For a larger change, open an issue first so the scope can be agreed.
- Keep each pull request focused on one improvement.

## Making a change

1. Fork the repository and create a branch for your change.
2. Edit the relevant file. Skills are plain text/Markdown, so no build step is needed.
3. If you change behaviour or structure, update the README or tests where relevant.
4. Run the tests if you have Python available:

   ```bash
   python -m  unittest discover -s tests -v
   ```

   If you cannot run them, say so in the pull request rather than guessing.
5. Open a pull request explaining what changed, why, and how you checked it. Include a short before/after example for skill wording changes.

## Skill writing guidelines

- Write for students: plain language, concrete steps, no hype.
- Do not encourage academic dishonesty, fabricated experience, or misleading posts/resumes.
- Prefer asking clarifying questions over inventing facts about the user.
- Keep skills copy-and-paste friendly and tool-agnostic where possible.

## Reporting problems

Use the issue templates. Include the skill name, what you asked, what happened, and what you expected. Remove personal information from examples before posting.
