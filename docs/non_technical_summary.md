# Nontechnical Summary: Current UK REIT Studies

Martin Griffin | Modules 1-9 | Updated 31 December 2026

## Question

Can machine learning improve the identification of relative value and financial resilience across UK listed REITs in a higher-rate environment, compared with conventional investment and credit models, UK government bonds and sterling corporate bonds?

## What Has Been Done

The current work investigates how UK property shares move together and with rates, then tests whether models generalise to later dates. Seven calculation notebooks cover probability, statistics, splitting, performance, validation, KNN sensitivity and bond-file reconciliation. Module 9 adds decision-tree teaching and an independently refitted historical classifier.

The ten-company daily snapshot has 1,260 price rows and 1,259 return rows. The separate Module 9 classifier has 2,072 development observations, a 30-row embargo and 800 historical holdout observations. Those observations are issuer-months, not 800 independent market periods.

## What the Results Show

Shares co-move much more than an independence assumption implies. Rate associations are material in this sample, but an association is not a causal forecast. Random splitting can overstate performance relative to chronological tests. The current M7 model does not beat its majority baseline. M8's encouraging test result does not continue in its later window. The M9 tree does not beat the retained simpler Brier comparator.

These are useful negative and mixed findings: they limit the strength of any investment claim. The full relative-value and funding-resilience research plan remains a broader proposed study; these module results do not complete all of it.

## What Remains Uncertain

The saved monthly bond files agree internally but their original source series and build route are not authenticated. Dividend adjustments, delisted-company coverage and real-time data vintages are incompletely established. Recreating current calculations does not prove the selection or test-data history of earlier experiments.

## Files and Checks

[Current results](../RECONSTRUCTION_STATUS.md), [datasheet](datasheet.md), [model card](model_card.md) and [run guide](../RUN_GUIDE.md) describe the same current release. The update report distinguishes file matching from documentation and reproduction checks. No Imperial grade, submission or certificate-completion claim is made.
