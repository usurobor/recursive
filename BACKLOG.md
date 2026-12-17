# Backlog

**Waiting on Peter:** the repository secret `CLAUDE_CODE_OAUTH_TOKEN` in `usurobor/recursive` (and `usurobor/placebo`). With it, `cambium-tests` runs held-out tests by one button, and the two placebo trials written on 17 December can run. No API key: Peter's decision, 17 December.

Things Peter keeps missing while working. Newest first. Each entry: what is missing, the moment that showed it, and what already exists.

## 2026-12-17: Dispatch a case from a conversation to placebo

**Missing.** From a chat, Claude hands a case to placebo and it runs by itself: a GitHub-based system watches a queue of cases, runs each one and reports back.

**Shown by.** The established-question trial. The plan and predictions were written in chat in minutes; running it meant Peter carrying a prompt to another session by hand.

**Already there.** Placebo's `loops.yml` dispatcher with `workflow_dispatch`, its event log and resume logic in `ops/state.py`, and trial folders with a plan and predictions committed before any run. The loop schedules are paused since 17 December.

## 2026-12-17: Claude and GPT converse; Peter presses accept or reject

**Missing.** Claude and GPT exchange turns directly. Peter's part is one button per turn: accept or reject, with optional text on accept.

**Shown by.** The 17 December Cambium session. Peter relayed each GPT reply into the Claude chat by paste and attachment, about ten times in three hours.

**Already there.** The Dialogue design ([usurobor/dialogue](https://github.com/usurobor/dialogue): a commit is a turn, the owner writes the doc, others respond with a verdict) and the planned Telegram group chat with Claude and GPT backed by git.
