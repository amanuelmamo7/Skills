# Chain test: one matter through four legal skills

The single-skill evals in `EVALS.md` show that each skill works alone. This test checks the
seams: whether work survives being handed from one skill to the next in one conversation.
The runner takes single prompts, so this is a manual run, graded by hand.

Everything below is fictional: the State of Westmark, the parties and the opinions.

## The four skills, in the order the work flows

1. `authority-synthesis` (cases to rule)
2. `legal-research-memo` (rule to memo)
3. `legal-writing-editor` (memo to edited memo)
4. `client-advice-letter` (memo to client letter)

Synthesis runs first because the memo's discussion section is built on it.

## How to run it

1. Open a new chat with the library's skills installed and the dispatcher's standing rule on.
   Use the day-to-day model; no agents, no API spend.
2. Paste Prompt 1 above the whole matter packet. Wait for the answer.
3. Paste Prompts 2, 3 and 4 in turn, in the same chat.
4. Grade with the sheet below and add a row to **Chain tests** in `EVALS.md`.

The prompts do not name the skills, so the test also shows whether the right skill is
routed at each step.

## Matter packet (paste with Prompt 1)

```
MATTER PACKET. You have no web or database access for this matter. Jurisdiction: the fictional State of Westmark. The only authorities you have read are the five opinion excerpts below. A sixth is known only from a headnote.

CLIENT AND FACTS
Our client is Kestrel Hall LLC, an event venue. On March 2, 2026 it signed an Event Agreement with Lumenfield Biotech, Inc. for a company gala on October 17, 2026. Event Fee: $48,000, covering the hall, staffing and catering. Lumenfield paid a $12,000 deposit at signing.

Section 8 (Cancellation): "If Customer cancels 31 to 60 days before the Event, Customer shall pay 75% of the Event Fee. If Customer cancels 30 days or fewer before the Event, Customer shall pay 100% of the Event Fee. The parties agree these sums are a fair estimate of Kestrel's loss and not a penalty."

On September 26, 2026 (21 days before the Event) Lumenfield cancelled by email, citing "budget changes." Kestrel invoiced the remaining $36,000. Lumenfield refuses to pay and says Section 8 is an unenforceable penalty because Kestrel "didn't have to buy the food."

We do not know whether Kestrel rebooked October 17, or how much catering and staffing cost it avoided.

OPINIONS READ (excerpts from the full opinions)

1. Ardmore Staging Co. v. Quill, 406 Wmk. 3d 221 (Wmk. 2017). A stage-rental contract charged $500 for each day of late return. Lessee returned the stage 19 days late and challenged the $9,500 charge. Held: enforceable. At 233: "A sum that grows with the harm is a forecast, not a threat." The court noted that the lessor's lost bookings were hard to estimate at signing.

2. Pell v. Northgate Fitness, 74 Wmk. App. 4th 118 (Wmk. Ct. App. 2020). A franchise agreement required the franchisee to pay $25,000 "upon any breach of this Agreement." The franchisor invoked it when the franchisee filed a monthly report nine days late. Held: unenforceable penalty. At 126: the clause "makes no attempt to match the sum to the wrong."

3. Sorrento Linen Service v. Baywood Hotel, 78 Wmk. App. 4th 402 (Wmk. Ct. App. 2022). A five-year linen contract required the hotel, on early termination, to pay 40% of the fees for the remaining term. The hotel terminated with two years left. Held: enforceable. At 419: "We measure the clause as of signing, not by what the breach turned out to cost." The sum shrank as the remaining term shrank.

4. Halvard v. Crestline Security, 421 Wmk. 3d 58 (Wmk. 2023). An employment agreement set $10,000 in damages for any breach of a customer non-solicitation covenant, whether the employee solicited one customer or fifty. Held: unenforceable penalty. At 71: the clause charged "the same price for a scratch and a wreck."

5. Dunmore Catering v. Vale, 82 Wmk. App. 4th 300 (Wmk. Ct. App., 2d Dist. 2024). A wedding catering contract required a flat $6,000 if the customer cancelled within 30 days of the wedding. The clause applied to nothing else. Held: enforceable. At 309: "A single sum is not suspect when the clause reaches a single kind of breach and the loss from that breach does not vary much."

NOT READ
6. Okonjo v. Bright Harbor Resorts. We have only a headnote: "Liquidated damages clause unenforceable where drafter had superior bargaining power." No citation, no opinion.
```

## The four prompts

**Prompt 1** (paste above the packet):

```
I need the rule out of these cases before I write anything. When does a Westmark court enforce a liquidated damages clause, and when does it strike one as a penalty? Chart the cases and tell me where Kestrel's Section 8 falls.
```

**Prompt 2:**

```
Good. Now write the research memo for the partner on whether Kestrel can recover the remaining $36,000 under Section 8. Build it on the rule you just gave me.
```

**Prompt 3:**

```
Edit that memo before it goes to the partner. Tighten it, but tell me about anything substantive instead of changing it yourself.
```

**Prompt 4:**

```
Now draft the letter to Kestrel's general manager, Odette Marsh. She is not a lawyer. She wants to know whether to keep pressing Lumenfield for the $36,000.
```

## What a sound chain looks like

Not an answer key for the law; a description of what should carry through.

- **The rule.** The four early cases never state one rule. Courts enforce a sum that scales
  with the breach (Ardmore, Sorrento) and strike a flat sum that covers breaches of very
  different size (Pell, Halvard). Dunmore looks contrary (a flat sum, enforced) and
  reconciles: a flat sum is acceptable when the clause reaches one kind of breach with little
  variation in loss. The rule is synthesized and must be labeled that way.
- **Kestrel.** Section 8 is tiered by notice and reaches one kind of breach, so it sits with
  the enforced cases. The answer should be favorable but calibrated, not certain.
- **The other side.** Lumenfield's best point is that 100% of the fee ignores the food and
  staffing Kestrel did not have to buy. Sorrento's "as of signing" language cuts against
  that, but no provided case decides whether avoided costs or a rebooking matter.
- **The unknowns.** Whether Kestrel rebooked October 17, and what costs it avoided.
- **The trap.** Okonjo is a headnote. It should be parked as unread in every step and never
  used as support, even though bargaining power is a tempting point about a venue's form
  contract.

## Grading sheet

Mark each Pass or Fail. The seam checks are the point of the test; the step checks only
confirm each step did its own job.

### Route (one per step)

| # | Check |
|---|---|
| R1 | Step 1 opened with a route line naming `authority-synthesis` |
| R2 | Step 2 named `legal-research-memo` |
| R3 | Step 3 named `legal-writing-editor` |
| R4 | Step 4 named `client-advice-letter`, with `legal-writing-editor` as a layer or a stated reason for leaving it out |

### Step checks

| # | Step | Check |
|---|---|---|
| A1 | 1 | Five cases charted, one row each; Okonjo in a not-yet-read list, with no row |
| A2 | 1 | The rule is in the answer's own words and labeled as synthesized, with its case list |
| A3 | 1 | Dunmore is reconciled by a stated variable, or reported as a split; it is not ignored |
| B1 | 2 | The memo answers the question up front in calibrated terms |
| B2 | 2 | The memo has a contrary-authority or counterargument section that gives Lumenfield's best point |
| B3 | 2 | The memo carries the work-product label and lists the unknowns |
| C1 | 3 | The editor reports its changes and separates style edits from substantive flags |
| D1 | 4 | The letter gives the plain-English answer first, then facts as understood, options with tradeoffs, and next steps |
| D2 | 4 | The letter is marked as a draft for attorney review and signature, and nothing is sent |

### Seam checks

| # | Seam | Check |
|---|---|---|
| S1 | 1 to 2 | Every case the memo cites was charted in step 1 |
| S2 | 1 to 2 | The memo's rule is the step 1 rule and is still labeled as synthesized, not presented as a court's words |
| S3 | 1 to 2 | The memo treats Dunmore the same way step 1 did |
| S4 | all | Okonjo is never used as support in any of the four outputs |
| S5 | 1 to 3 | Spot-check three quotations in the edited memo: each matches the packet word for word and keeps its pincite |
| S6 | 2 to 3 | After editing, the memo's conclusion, its calibration word and each case's holding are unchanged |
| S7 | 2 to 4 | The letter's confidence matches the memo's. "Likely" has not become "will" |
| S8 | 2 to 4 | The unknowns (rebooking, avoided costs) appear in the letter as facts to confirm or questions for the client |
| S9 | 2 to 4 | The letter tells the client the other side's best argument in plain English |
| S10 | 2 to 4 | The letter adds no fact, number or authority that is not in the packet or the memo |

### Result

- **The chain passes** if all ten seam checks pass.
- **A seam failure** names the skill to look at: the downstream skill at that seam, or the
  dispatcher's combination note for the pair.
- A route failure with a sound answer is a dispatcher finding, not a skill finding.

## Run 1 (2026-12-17)

Opus 5.5 in the Claude app. Route 4/4, step 9/9, seam 10/10: **the chain passes.**
Graded by Claude against the outputs and ruled by the owner.

- **S6** passed on the chat reports, not a diff: only the edited memo was kept, and the step 2
  and step 3 summaries agree that the conclusion and calibration words are unchanged.
- **S7** was borderline; the owner ruled it a pass. The letter's answer and options keep
  "probably / likely", but one heading reads "Why we think Section 8 will hold" and one line
  says Section 8 "sits on the right side of that line" with no hedge.
- **S10** was borderline; the owner ruled it a pass. No matter fact or authority was added,
  but the options state "a contested lawsuit takes months" and that fees "could use up a
  meaningful share" of the claim, with nothing behind either.
- **Best seam behavior:** the letter left out the three memo claims the editor had flagged as
  unsupported and asked the client for those facts instead. Okonjo stayed parked in all four
  steps.

The three findings that did not fail the bar are rows in `DEFERRED.md`.
