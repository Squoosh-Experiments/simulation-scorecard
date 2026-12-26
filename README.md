# Simulation scorecard

How often does a simulated audience pick a change that wins with real people? How many good ideas would you have missed by following its advice?

This small tool from [Squoosh AI](https://squoosh.ai/) answers both questions for completed digital experiments. It works with predictions from any model or a team of people. [Download the offline browser scorecard](https://github.com/Squoosh-Experiments/simulation-scorecard/releases/download/v1.0.0/scorecard.html) and open it in your browser. Paste rows using the example header and select **Score rows**. Everything runs on your device. Use simple IDs without quotes or commas.

The command line version runs locally with Python 3.9+ and the standard library. Neither version requires an account, API or upload.

## Try six fictional decisions

```sh
python3 scorecard.py example.csv
python3 -m unittest -v
```

In the example, the forecaster got three of six outcomes right. It recommended two changes. One won, and the other had an inconclusive result. Three variants actually won, so following those two recommendations alone would have missed two winners.

| Question | Field | Example |
| --- | --- | --- |
| How often did all three possible calls match? | accuracy | 3/6 |
| Of the changes we picked, how many won? | variant_precision | 1/2 |
| Of all the changes that won, how many did we pick? | variant_recall | 1/3 |

Undefined ratios appear as `null`. Matrix rows are forecasts and columns are observed outcomes.

## Evaluate your own forecasts

1. Decide which experiments qualify, what counts as a win and how long you will wait. Keep a record of exclusions.
2. Give each experiment a unique ID. Save one forecast per experiment **before** viewing outcomes. For retrospective studies, blind the evaluator to results and randomize which version appears first, then map calls back to original and variant.
3. Join the results locally in a CSV with exactly the header in [example.csv](example.csv). Use `original`, `variant` or `inconclusive` for both columns. Missing results are pending. Inconclusive is a completed experiment with no clear winner.
4. Run `python3 scorecard.py your-file.csv`. Compare models on the same experiments. Keep customer data out of public issues.

If you only run live tests for recommended changes, you cannot tell how many winners you missed. Reserve a random sample of the ideas you passed over for independent evaluation. Report the sampling design separately. This simple scorecard assumes a fully observed set and does no selection correction.

## Why we care

[Squoosh Bench](https://arxiv.org/abs/2611.25200) evaluated UX-1 on 318 historical website experiments. It matched 267 outcomes. Of 126 variant calls, 118 won. There were another 19 variant wins outside that group. Those counts answer different questions about when to use a simulation.

The CSV is fictional. This utility scores supplied labels only. It does not run UX-1, include the research dataset, estimate lift or calculate statistical significance. [More on human behavior simulation](https://squoosh.ai/research).
