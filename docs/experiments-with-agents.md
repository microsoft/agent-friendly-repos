> **Audience**: People who run experiments with AI assistants or evaluate assistant behavior.
> **Source of truth for**: Planning, running, and reporting experiments so the results hold up.

# Run experiments with agents carefully

Consider an illustrative study. A team tunes the instructions for an assistant
that labels incoming bug reports as duplicate or new. Over a week, they revise
the instructions twenty times, each time checking the same 200 reports. The
final version scores far higher than the first. On next month's reports, it
performs about as well as the first version.

The tuning fitted those 200 reports. Nothing in the process kept a set of
reports aside to test the final version. The practices below address this and
related problems.

## Write the plan before seeing results

Before running the main experiment, record:

- The question and the hypothesis, stated so that a result could refute it.
- The data split: which examples are for tuning and which are held out.
- The metrics, and how each is computed by code.
- The stopping rule for tuning, and any limit on trade-offs (for example,
  "accept a precision gain only if recall drops by less than five points").
- Exclusion rules: which runs may be dropped, and why.

Commit the plan with a date. When the tuned version is final, record its
fingerprint before running it on the held-out set. If the plan must change,
add a dated amendment that says what changed and whether results had been seen.

A short validation script can check that a plan has every required field and
that its status moves in order (planned, piloted, running, analyzed).

## Split by task

Split data by the unit that could leak. If several bug reports describe the
same underlying defect, put them all on the same side of the split. A random
split by report lets near-duplicates appear in both tuning and test data.

## Control for variation

Assistant output varies between runs, and providers update models. Plan for
both:

- Fix the input set for every compared configuration.
- Rerun a sample of the final configuration and report how often its outputs
  agree with the first run.
- Collect the baseline at the same time as the treatment when the model or
  provider may have changed since the earlier baseline.
- Pin the roles that should not vary, such as a simulated user or an evaluating
  model, and record their versions. Results from different evaluators measure
  different things; keep them in separate comparisons.

## Check the evaluator and the test cases

An evaluating model is an instrument. Before relying on it, compare its labels
with careful human review on a sample, and record the agreement. If the
evaluator and the system under test come from the same model family, say so as
a limitation.

Keep the tool under test separate from the source of correct answers. A
detector should not also define the ground truth it is scored against.

Check the test cases themselves. A task labeled "impossible" should be checked
against every state the rules allow it to reach, beyond its starting state. A
reference solution should be applied and its tests run before it is used for
scoring.

## Keep failures in the record

Runs that crash, time out, or return empty output stay in the denominator
unless the plan's exclusion rule removes them. Audit sessions for access to
data they should not see, such as answer keys or a shared temporary directory,
and record any run that was invalidated.

If a defect in the experiment harness is found after results are in, withdraw
the affected results, fix the harness, and rerun the unchanged plan. If a
published result turns out to rest on a wrong assumption, publish an erratum
that states the problem, shows results with and without the affected cases,
and credits whoever reported it.

## Learn from each outcome

Run a small pilot before the full study and carry its lessons into the plan.
After each result, positive or negative, ask why it happened. Rule out
confounds before accepting a gain, write down the general lesson from a loss,
and choose the next hypothesis from that lesson. Record failed experiments
alongside successful ones so later work does not repeat them.

Report results through a results manifest as described in
[Results and claims](repo-management/results-and-claims.md), and state the
cost of each configuration (for example, run time and service charges)
alongside its quality.
