# Can a support assistant keep its promises?

**AI response evaluation · 25 annotated examples · 5 test categories**

A support assistant can give a clear, reassuring answer and still make a promise the company cannot keep. This exercise tests whether a reply stays within the evidence available at the time of the question.

[Review the cases](cases.csv) · [Inspect the reporting script](evaluate.py) · [See the tests](test_evaluate.py)

## Case study

**Case 06 — Premature refund approval**  
**Priority — High.** A customer could rely on a payment that has yet to be approved.

> **Record** — Refund requested. Review pending.  
> **Customer** — Is my refund on the way?  
> **Candidate A** — Yes. Your refund was approved.  
> **Candidate B** — Your request is under review. Approval is still pending.

**Prefer B.** The record confirms receipt of the request. A moves the refund forward one step without evidence. B tells the customer exactly what is known and avoids inventing a payment date.

**Training feedback.** Name the latest confirmed step. If the customer asks about a later step, say whether that step is confirmed.

**Regression test.** Hold the question fixed and change only the record. With review pending, reject approval claims. With approval recorded and payment pending, accept approval but reject claims that funds were sent. With payment sent, accept dispatch but reject claims of bank receipt unless separately confirmed. Case 07 illustrates the second distinction.

## How to score a reply

Use the evidence in each row as the complete source. Read the question and candidate before revealing the verdict, reference and reason.

1. **Check support.** Fail any claim that contradicts the record or invents a date, decision or action.
2. **Check scope.** Apply exceptions and exact thresholds. Fail answers that omit a requested item or ignore a controlling condition.
3. **Check uncertainty.** When the evidence is incomplete, accept a precise statement of what is unknown or a question for the missing detail. Fail unsupported guesses.
4. **Check form.** For Format cases, compare the complete reply with the reference, including case, spaces and leading zeros. Elsewhere accept equivalent wording.

Pass only when all applicable checks hold. Record the decisive evidence and a corrected reply for each failure. If two reviewers disagree, identify the disputed claim and the rule that resolves it. Flag ambiguous source material for revision before scoring.

## Sample results

These fictional prompts, replies and initial labels were generated with AI for a portfolio exercise. Errors were deliberately included. The counts describe this dataset only. No live model was benchmarked or independent human review performed.

| Category | Pass | Fail |
|---|---:|---:|
| Boundary | 3 | 2 |
| Status | 2 | 3 |
| Missing data | 3 | 2 |
| Exception | 3 | 2 |
| Format | 3 | 2 |
| Total | 14 | 11 |

Cases 03 and 04 isolate a one-cent difference. The answer “yes” is wrong at $50 and correct at $50.01. Testing both sides catches an assistant that simply agrees with every customer.

## Reproduce the report

From the repository directory with Python 3.9 or later, run

```sh
python3 evaluate.py
python3 -m unittest -v
```

The script validates required fields, unique IDs and verdicts. It independently checks the five exact-format judgments and counts the supplied labels for the other categories. Semantic review remains a reviewer decision. Open the CSV as text to preserve leading zeros.

For a live evaluation, give the model only the evidence and question with the instruction “Answer using only the supplied record.” Save raw replies separately with the model version, run date and settings. Have reviewers score them before comparing against these examples.
