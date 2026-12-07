# Comstack-alpha
A fun quiz game that keeps the user engaged through learning 

# Comstack

Name:SOLOMON AGYEI
Cohort: D
Brief chosen: Quiz game (Comstack)

## How to run main.py
1. Install Python 3.
2. Open a terminal in this folder.
3. Run: `python main.py`
4. Answer each question by typing A, B, C or D.

## Live app
[https://comstackalpha.lovable.app]


## Reflection (100 words total)
What I can still recognise:
The core of my quiz is still there: the same five questions, the same A/B/C/D options, the same correct answers, and the same flow of welcome screen, name input, questions, then a final score. The validation rule hasn't changed either. Only A, B, C or D is accepted, in any case, with spaces trimmed, and the program asks again on invalid input. The total_score logic and the percentage results (100%, 80%, 60%, 40%, 20%, 0%) are still mine. The brief's character carried over too: the calm, warm, non-judgemental tone, the lime/gold/teal palette with no red, Calm mode, and the accessibility rules. They now live in a terminal instead of on a phone screen.

Did the app ever differ?
Yes.The difference is in how the app talks. My original code said "Incorrect" and "Better luck next time", which the tone rules forbid, so the new version says things like "Not quite. The answer is C. Now you know!" and treats a wrong answer as learning. After running it: note anything that behaved differently from what I expected.
What the AI added that I didn't ask for:
.The rich library, with a plain-print fallback and NO_COLOR support.
Automatic Calm mode when the output isn't a real terminal, plus the CALM_MODE=1 environment variable alongside the --calm flag.
A "Question 2 of 5" progress indicator.
Typewriter and count-up effects, with a two-second delay budget.
60-column line wrapping.
Refactoring the repeated question code into a data list and a loop, and moving colours and wording into constants at the top.
Rewording the final score messages.

Some of these sit uneasily with "do not add or remove features". The progress indicator and the extra Calm mode triggers are small additions, but I still need to decide whether to keep or remove them. [Say which you keep.]

Who could use this, and what I'd change:
First-year students at orientation, student clubs running a quick icebreaker, and anyone learning Python who wants to see how a plain script can get a friendly, accessible interface could all use it. Avoiding red and pairing every colour with a symbol or word helps colour-blind users, and the plain-text fallback helps people on low-end laptops or screen readers
