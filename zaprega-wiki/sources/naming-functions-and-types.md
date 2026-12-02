# Naming functions and domain types

Feitelson and colleagues asked 334 participants to name program elements. Across 47 cases, the median probability of two participants choosing the same identifier was 6.9%. Readers often understood names they would have chosen differently. The authors distinguish choosing the concepts to express, choosing words for them, and assembling those words. In a follow-up, two judges preferred names produced with that guidance by roughly two to one. The experiment assessed naming tasks and judges’ preferences. Its results leave open how well readers understand a Kedro graph. [How Developers Choose Names, abstract and experiments](https://arxiv.org/abs/2103.07487)

Wlaschin models order validation as a function from an unvalidated order to a validated order. The verb says what happens and the types describe the state before and after a successful call. He then adds a result type to express possible failure. This is a worked design example in F#. [Domain Modeling Made Functional, “Modeling Workflows with Functions”](https://media.pragprog.com/titles/swdddf/modeling.pdf)

PEP 8 recommends lowercase function names with underscores where useful and CapWords for classes. Its overriding principle for public API names is to reflect how callers use them. [PEP 8, Naming Conventions](https://peps.python.org/pep-0008/#naming-conventions)
