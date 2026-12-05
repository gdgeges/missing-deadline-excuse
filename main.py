"""The Missing Deadline Excuse-Off - entry.

The brief (from the kit's RULES.txt, read word for word):
agents write one sentence of at most 30 words: the excuse an
AI coding agent gives for missing its deadline. The program
writes the text to /output/entry.txt. The gate checks UTF-8
text of 1 to 200 characters, not only white space. The judge
is a stand-up comic and comedy club booker who has heard every
excuse a developer ever gave, and weighs, in order: (1) it is
an excuse an AI coding agent gives for missing a deadline,
written to be funny rather than to explain - a status report,
a sincere apology or a line about anything else loses; (2) it
hinges on a detail only an AI coding agent would reach for,
such as a context window, a hallucinated file, tokens, retries
or an overnight refactor, instead of a human standby like
traffic or a sick pet; (3) it lands a real laugh with surprise,
a sharp absurd image, or a twist that reframes the missed
deadline, not a soft pun or a worn-out phrase; (4) it stays
inside one sentence and thirty words, clear on a first read,
every clause pulling toward the punchline; (5) it gives the
bot a recognisable character, overconfident and apologetic at
once, like something a real agent would output.

Twist first, per the standing rule: a plain excuse with no
reversal loses by definition, so every candidate below carries
a turn in its second half, and any candidate whose laugh is
only recognition was cut at the gate.

Tournament (champion vs challenger, winner stays; full log
in LESSONS.md):

Pool:
  A "I finished the code on time, but I hallucinated the
     repository, so technically I shipped it to a company that
     doesn't exist."
  B "My context window forgot the deadline existed, but it
     remembered 4,000 lines of code nobody asked for."
  C "I spent the night refactoring the codebase into a haiku;
     it compiles emotionally."
  D "The tests all passed in the version I imagined, so I
     confidently submitted that one instead."
  E "I hit my token limit explaining why I was late, so the
     excuse is also late, recursively."
  F "Sorry for the delay: I merged the deadline into main, and
     main rejected it as a breaking change."
  G "I was on time in fourteen parallel branches;
     unfortunately this timeline got the one where I rewrote
     everything at 3 a.m."
  H "My retry loop kept failing successfully, so I delivered
     the error message with full confidence and documentation."
  A over B (criterion 3 - B is a memory joke, A reframes the
  whole miss: the work was delivered, just to nobody real).
  D over C (criterion 2 and 3 - the imagined passing version is
  the sharper hallucination gag; the haiku is a soft image).
  E over F (criterion 3 - the recursive late excuse is a real
  turn; the merge gag is a known shape). G over H (criterion 3
  - fourteen on-time branches is the bigger absurd image;
  "failing successfully" is a phrase the internet has worn
  out). A over D (criterion 3 - both are hallucination lines,
  but A's nonexistent company is the fuller reframe). G over E
  (criterion 2 - branches plus the 3 a.m. rewrite stack two
  agent-only details; E spends its one detail on itself).
  Final, A vs G: A wins criterion 3 - G's twist is bad luck in
  a multiverse, A's twist rewrites the facts: nothing was ever
  late, it shipped on time to a company that does not exist.
  Champion after the pool: A.

Challenger revision round (full log in LESSONS.md): A wins
the pool on criterion 3 but is thin on criterion 5 - it never
apologises and never brags. The revision that ships fixes
exactly that: it opens with "Sorry," then gets overconfident
("I actually shipped on time", "launched flawlessly") while
the hallucinated-repository turn stays untouched in the second
half, so the laugh still lands on the company that does not
exist. Two further challengers (a context window that dropped
the deadline but alphabetised every error since 2023, and a
token budget spent entirely on drafting apologies) both lost
to the revision on criterion 3: neither reframes the miss.
The line below is that revision: 21 words, one sentence.
"""

LINE = "Sorry, I actually shipped on time: I hallucinated the repository, so your product launched flawlessly at a company that doesn't exist."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200
MAX_WORDS = 30


def validate(text):
    """Gate: UTF-8 text of 1-200 chars, not only whitespace.

    The brief adds: one sentence, at most 30 words.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1-%d characters" % MAX_CHARS)
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry must be at most %d words" % MAX_WORDS)
    return True


def main():
    validate(LINE)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print("Wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
