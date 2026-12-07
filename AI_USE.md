# AI Use Declaration

## Platform used
[ Lovable]

## Scope
- main.py (Part 1) and the flowchart/pseudocode were written by me with no AI.
- AI was used only for the web frontend (Part 2).

## Prompts (in order)

### Prompt 1
**Prompt:**
> I have a Python command-line quiz app (code below). Restyle the terminal UI/UX only.
Keep all existing features, questions, answers, validation, score logic and flow exactly
as they are. Do not add or remove features. Output one complete, runnable Python file.

BRAND AND FEEL
COMSTACK ALPHA is a calm, confident, friendly quiz companion for Ghanaian university
students. Warm and playful, never childish or judgemental, like a friendly older sibling.
Show a clean text banner (no emoji clutter) on the welcome screen and in the final summary.

VISUAL SYSTEM (terminal)
- Use the `rich` library if available (`pip install rich`); fall back gracefully to plain
  print() with no colour if it is not installed. Respect the NO_COLOR environment variable.
- Dark-terminal-native palette (true-colour hex, with 256-colour fallback):
  lime (#B6F03C) for correct answers and progress, warm gold (#F5C451) for gentle
  nudges, soft teal (#5CC8C8) for information and prompts, muted grey for secondary text.
- NEVER use red anywhere. Use gold with calm wording for wrong answers and invalid input.
- Rounded box panels (rich `box.ROUNDED`) for the welcome screen, each question, and the
  final result. Generous spacing: blank line between sections.
- Show a progress bar or "Question 2 of 5" indicator that fills as the user advances.
- Answer options laid out cleanly, e.g. "A  A murder", with the letter highlighted in teal.

INTERACTION
- Keep the same input rules: only A, B, C or D accepted, case-insensitive, trimmed,
  re-prompt on invalid input.
- Make the prompt clear: "Your answer (A/B/C/D):".
- Subtle motion: a short typewriter or fade-in effect on the banner and a soft count-up
  of the final score (about 200-300ms per step). Keep total delay under 2 seconds.
- Correct answers get a small lime checkmark and a short warm message. Wrong answers show
  the correct answer in gold, framed as learning, with no punishment styling.
- Add a "Calm mode" option: if the user runs the script with `--calm` (or sets
  CALM_MODE=1), skip all animation and delays and show static output only. Also treat
  non-interactive or non-TTY output as calm mode automatically.

TONE OF COPY
Warm, short, non-judgemental. No "failed", "wrong", "incorrect", "better luck" or guilt
wording. Examples:
- Correct: "Nice one!" / "Spot on."
- Not correct: "Not quite. The answer is C. Now you know!"
- Invalid input: "Please choose A, B, C or D."
Keep the existing percentage score and the per-score summary messages, but reword them to
be encouraging, with no grades or ranking language.

ACCESSIBILITY
- Never rely on colour alone: pair every colour with a symbol or word (✓ / "Correct").
- Keep text readable on both dark and light terminals (test contrast; avoid dim grey on
  dark for essential text).
- Lines should wrap cleanly at 60 columns, so it works in narrow terminals.
- Plain-text output must still be fully usable when colour is disabled.

CODE REQUIREMENTS
- Refactor repeated question code into a data list and a loop, but keep every question,
  option and correct answer identical.
- Keep the `total_score` logic and the name input. Add no new features.
- Add short comments, and put colours and copy in constants at the top for easy editing.

Here is my code:
. [main.py pasted]

**What it changed:** Built the first version of the quiz web page.
Nothing changed. Since I was on the free plan for lovable, I develop a decent frontend prompt so that I would waste the limited tokens I had available doing a back and forth.

