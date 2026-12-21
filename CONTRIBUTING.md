# Contributing

This course is meant to be taught, forked, and adapted. Contributions that make it clearer for a beginner are welcome.

## Good contributions

- fixing a broken link, typo, or stale command
- clarifying an exercise that consistently confuses students
- adding a troubleshooting note for a real setup failure
- improving the starter projects without making them intimidating
- translating a lesson while keeping the same structure

## Content standards

1. Optimize for a motivated beginner, not an expert reader.
2. Prefer one concrete example over three abstract definitions.
3. Every lesson should end with something the student can show someone else.
4. Do not add a dependency unless the lesson explicitly teaches it.
5. Keep examples local-first and free of secrets.
6. Preserve the lesson numbering scheme (`lessons/NN-name/`).

## Before you open a pull request

1. Check the links you touched.
2. Run the repository checks:

   ```bash
   python3 scripts/check_links.py
   python3 -m compileall -q starter-projects
   ```

3. Read the changed lesson as if you were a fifteen-year-old student.
4. Keep the pull request small and explain what a student would do differently after your change.

## Adapting the course for your own setting

You do not need permission to fork this course for a club, classroom, or one-on-one tutoring. If you make a local variant, keep the attribution and license notice, and consider sending back changes that would help other teachers.

## Instructor-only material

Anything under `docs/instructors/` should help a teacher run a session, not just describe the topic. Keep it practical: timing, failure modes, what to say, what to do when it goes wrong.

## Reporting a problem

Use the issue templates on GitHub. For anything involving student safety or a security issue, read [SECURITY.md](SECURITY.md) first.
