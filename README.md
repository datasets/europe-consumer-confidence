Hungarian consumers cheered up abruptly in 2026, while those in most of Europe grew gloomier. This dataset holds consumer confidence and economic sentiment for 32 European countries, month by month, for some since 1985.

## What stands out

- **In Hungary the balance jumped from −16 in April 2026 to −2 in May.** In July it was just above zero, for the first time since 2019. By November it had slipped to −5.
- **In 23 of the 32 countries it was lower in November 2026 than a year earlier.** Portugal, Cyprus and North Macedonia fell by about 10 points.
- **In Italy it fell from −17 to −25**, but a new firm took over the survey there in September, which may explain part of the drop.
- **Greeks give the gloomiest answers**, at −51. They usually do: their average since 1985 is −40.
- **In the EU as a whole gloomy answers outweigh hopeful ones**, as they have in every month since 1985.

## Data

`data/monthly.csv`: one row per country and month, with consumer confidence and the wider Economic Sentiment Indicator, which adds what factories, services, shops and builders say.

## How to read it

- **Consumer confidence is a balance**, not a percentage of people. The survey asks about a household's own finances over the past and next 12 months, the country's economy over the next 12 months, and plans for big purchases. Hopeful answers count for, gloomy ones against, and the four results are averaged.
- **Economic sentiment is an index.** Around 100 is a country's own average since 2000.

## Caveats

- **Compare changes, not levels.** People in some countries answer more gloomily than in others whatever happens.
- **Survey firms change now and then**, which can shift a country's figures: Italy's did in September 2026 and Estonia's in May 2026.
- **Economic sentiment is blank for Malta since May 2026** and for the early years of Croatia, Hungary, Spain, Portugal and Latvia.
- **Both are adjusted for the season**, so past figures shift a little with each update.
- **Series start in different years**, many between 1995 and 2005. Italy has no figure for April 2020, Latvia none from April 2000 to April 2001.
- **The United Kingdom, Switzerland and Norway are not in Eurostat's table.**

## Source and licence

European Commission business and consumer surveys, published by Eurostat: [consumer surveys](https://doi.org/10.2908/EI_BSCO_M) and [sentiment indicators](https://doi.org/10.2908/EI_BSSI_M_R2), retrieved 27 December 2026. Eurostat [allows reuse](https://ec.europa.eu/eurostat/help/copyright-notice), commercial or not, with credit; this dataset is CC BY 4.0. We joined the two; neither Eurostat nor the Commission is responsible for the result.

See also [leading indicators by country](https://datahub.io/core/oecd-leading-indicators), [EU unemployment](https://datahub.io/core/eu-unemployment-monthly), [EU inflation](https://datahub.io/core/eu-inflation-monthly) and [industrial production by European country](https://datahub.io/core/eu-industrial-production).

## Upkeep

Updated monthly: the figures come out near the end of the month they describe, and a job fetches and checks them. December's come early in January. Figures quoted here run to November 2026.
