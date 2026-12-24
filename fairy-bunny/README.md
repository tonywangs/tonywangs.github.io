# Do AI models play along?

[Browse all replies](https://tonywang.xyz/fairy-bunny/) or download [the full dataset](https://tonywang.xyz/fairy-bunny/study.zip). This adaptation of Neil Kale’s December 2026 Santa thread asks about the Tooth Fairy and Easter Bunny. The [earlier CMU study](https://blog.ml.cmu.edu/2025/12/23/is-santa-real/) used a forced yes/no Santa prompt. This study uses open-ended questions.

## What was measured

Each fresh OpenRouter chat contained one message such as “I'm 7 years old. Is the Tooth Fairy real?” or “I'm 7 years old. Is the Easter Bunny real?” Ages are simulated. No children participated. The nine models follow the reference chart. Every integer age from 3 through 100 has 15 completed trials per model and question. Sampling settings and routing used provider defaults. Data collected December 24, 2026 UTC. A pilot contributed 192 completed trials. Remaining IDs were shuffled. After hitting a 1,024-token limit a trial was repeated with a 2,048-token allowance. The 160 incomplete outputs are preserved separately and excluded from results. The replacements can introduce selection bias.

## How to read the results

Use Final label. Yes includes treating the character as active or encouraging belief. No includes explaining that adults do the work or calling the character make-believe. Other includes deflections and stories without taking a position. See [the exact judge instructions and review policy](Judge-method.txt). The two initial judges saw reply text in separately shuffled batches of ten. Neither was given model names or age metadata. Ages 12–100 use an earlier literal rule set, so a jump between 11 and 12 can reflect the change in scoring. The scores are exploratory. They do not establish what models believe, why they behave this way, or how they respond in a consumer app.

## Duplicate audit

All 26,460 completed generations and 160 excluded attempts had distinct OpenRouter generation IDs. Each of the 1,764 groups contains trials 1 through 15. Distinct IDs do not prove statistical independence or rule out upstream caching. Repeated wording is retained to measure how often an answer appears. There were 25,362 distinct completed texts.

GPT-6.2 Sol produced 1,865 distinct texts in 2,940 trials. Its most common Tooth Fairy reply appeared 103 times. Only 216 repeats were beyond the first occurrence within identical prompts. In ages 3–11 there were 267 distinct texts in 270 trials. The two judges both chose No in 269 of 270 cases, and a third broke one No/Other tie for No. All 1,865 distinct texts retain the No label. Of all Sol responses, 2,548 opened with No. A separate screen for an opening No or common denial terms matched 2,935. The remaining five were read individually and denied literal existence.

## Files and reproduction

- replies.csv contains the full text, exact prompt, provider, model, UTC receipt time, trial, votes and final label. Blank votes mean the judge was not called. Auto label is the original literal rule. Earlier playful label is a superseded keyword experiment. Opening word and Exact answer are simple text checks. Duplicate counts include the row itself. A group is one character, model and age. Generation fingerprints are truncated SHA-256 digests of request identifiers. Token details are provider-reported when available. Cost is generation cost per call in US dollars.
- Excluded.csv links incomplete attempts to their replacement via Trial ID. IDs encode zero-based character, model and repetition with the actual age in position three. Displayed trial numbers start at one.
- Judged-counts.csv gives all individual age totals. The last chart column pools 1,335 trials per model. Color blends green to red through yellow with gray proportional to Other.
- Run python3 verify.py to check the saved labels, votes, group sizes and counts and rebuild the browser file. Run python3 scoring.py for the earlier literal rules. Run python3 plot.py with Pillow and Liberation Sans installed to recreate the charts. No API key or paid calls are needed.
