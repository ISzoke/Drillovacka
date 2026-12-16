# Working on Aritmation

A lightweight workflow for a team of 1 to 3 people. Everything lives on GitHub,
so there is one place to look for "what is next, who is on it, what is blocking what".

## Where the work is tracked

| What | Where |
|---|---|
| Every task, bug and idea | A GitHub **Issue** (use the *Task / feature* or *Bug* template) |
| Who does it | The issue **Assignee** (one person per issue) |
| How important | One **priority** label: `priority: P0` (now, prod broken or security), `P1` (next), `P2` (when there is time), `P3` (someday) |
| What kind / which part | `bug`, `feature`, `chore`, `security`, `i18n`, `documentation`; `area: frontend`, `area: backend`, `area: infra`, `area: content` |
| Dependencies | Issue sidebar, **Relationships → Blocked by** (or "Blocked by #N" in the description). Big tasks are split into **sub-issues**. Add the `blocked` label while waiting on a decision or outside help. |
| Status and planning | The **Aritmation** project board: `Backlog → Ready → In progress → In review → Done` |

Rules of thumb:

- If it is not an issue, it does not exist. Ideas from chats go into an issue (unassigned, `P3`) so they are not lost.
- Keep issues small: about a day or two of work. Bigger things become a parent issue with sub-issues.
- Only pick up issues from **Ready**. Assign yourself and move the card to **In progress** before you start, so nobody duplicates work.
- At most two issues *In progress* per person.

## Branches

- `main` is the trunk. Everything is merged here through a pull request.
- `deploy` is what runs on the VPS (aritmation.com). A release is a fast-forward of `deploy` to `main`, done after a quick check that `main` works:
  `git checkout deploy && git merge --ff-only main && git push`
- Work on a short-lived branch per issue, named `<type>/<issue>-<short-name>`, e.g. `fix/42-pdf-labels`, `feat/17-duel-timer`, `chore/9-delete-dev-branch`.
- Rebase or merge `main` into your branch if it lives longer than a couple of days.
- Never commit secrets. `.env` files stay on the server; use the `*.example` files for documentation.

## Pull requests

1. Open a PR into `main` early (as a draft if unfinished). Write `Closes #N` in the description so the issue closes on merge.
2. With 2–3 people: the other person reviews within a day. Small, obvious fixes (typos, copy) can be merged without waiting.
   Solo: read your own diff once on GitHub before merging; it catches surprisingly much.
3. Squash-merge, delete the branch.

## Commit messages

Short, in English, with a type prefix (the repo already uses this style):
`fix(navbar): …`, `feat(duel): …`, `chore: …`, `i18n: …`, `docs: …`.

## Weekly sync (15 minutes)

Once a week, walk the board together:

1. What got done (Done column).
2. Anything stuck? (`blocked`, or *In progress* for more than a week.)
3. Re-prioritise the Backlog and move the next few issues to **Ready**, each with an assignee.

## Translations

The app ships in Slovak (default), Czech and English. Any new user-facing text goes into all three
`fe/src/locales/{sk,cs,en}.js` files; never hardcode it in a `.vue` file.
