# Non-Technical Summary

## Current file update - 31 December 2026

The hub now includes seven completed calculation notebooks and the Module 9 R6 report and full pack. [Current results](../RECONSTRUCTION_STATUS.md) give the definitions and output summaries for the latest calculations. [Module 9](M09_Decision_Trees.md) records the decision-tree study. The earlier study documentation below is retained with its original samples and definitions.


Documentation updated, 31 December 2026. Covers Stage 1. Stage 2 will be added from Module 12.

## 1. The question

&nbsp;

UK property companies listed on the stock market (REITs) fell sharply when interest rates rose in 2022. The question is whether a model can give useful warning of a large fall, and how closely the sector's movements are associated with government bond yields.

## 2. What was done

&nbsp;

Five years of daily share prices for ten UK REITs were compared with UK government bond yields and the wider stock market, with longer histories used in later modules. Each module of the course added a method: probability, statistics, testing on unseen data, scoring and warning models. Models were tested on periods they had not seen, and compared with a simple rule: assume today's conditions continue.

## 3. What was found

&nbsp;

- Rates. Since July 2022, REIT returns have moved closely with the 10-year gilt yield. In a five-year regression, a 1 percentage point rise in the yield was associated with a fall of about 8% beyond the market's own move. This is an association, not proof that yields caused the fall.

- Common movement. The ten companies tended to rise and fall together, so holding all ten gave limited diversification in this period.

- Monthly returns. None of the tested models did better than assuming a return of zero.

- Warnings. In the main test, no model beat the simple rule. Over 1995 to 2020 the chosen model matched it; on 2020 to 2026 it raised no warnings at all. In Module 8 a nearest-neighbour model beat the rule on its test period, but the advantage did not hold in the months that followed.

- Holding or selling. A tuned model that chose each month between property shares and cash did no better than simply holding, for British Land since 2013 and for US property companies since 2000.

- Measuring risk. Since August 2022, British Land shares have fallen about 17% for each 1 percentage point rise in the gilt yield, before allowing for the wider market. This helps in deciding how much to hold. It does not say what happens next.

- Testing method. In deliberate demonstrations, shuffling dates before testing made weak models look strong. When models were tested in date order, that effect disappeared.

## 4. What it means

&nbsp;

Rate conditions are worth monitoring closely. On the evidence so far, no model here should be relied on to call the next fall, and the simple rule remains the benchmark.

## 5. Limits

&nbsp;

The data cover mainly one interest-rate cycle and only companies still listed today. Some results rest on a single test period. This is course work, not investment advice.

Evidence status: implementation checks pass, and the missing Module 8 aggregate outputs have been recovered from the original saved notebook. Some other module outputs and the original bond compilation remain unverified. The [verification register](verification_2026_12_31.md) separates these remaining dependencies from the completed documentation update.

## 6. Further reading

&nbsp;

| Topic | Link |
|---|---|
| UK interest rates and gilt yields | [Bank of England Database](https://www.bankofengland.co.uk/boeapps/database/) |
| Listed real estate in Europe | [EPRA](https://www.epra.com/) |
| Testing models on time-ordered data | [scikit-learn: time series split](https://scikit-learn.org/stable/modules/cross_validation.html#time-series-split) |
| Model cards | [Google Model Cards](https://modelcards.withgoogle.com/) |
