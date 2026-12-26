# Provenance

`ei_bsco_m-confidence.tsv.gz` (sha256 25c9553e65ee0a35017c15bd28bef85921505d803d301044a8cb6d11a75da7ef): first of two Eurostat tables, both taken from its API on 27 December 2026 with User-Agent `DataHub (+https://datahub.io)`:

- `ei_bsco_m-confidence.tsv.gz`: Consumer surveys, monthly (ei_bsco_m, https://doi.org/10.2908/EI_BSCO_M), consumer confidence indicator (BS-CSMCI), balance, adjusted for the season, to November 2026.
- `ei_bssi_m_r2-esi.tsv.gz`: Sentiment indicators, monthly (ei_bssi_m_r2, https://doi.org/10.2908/EI_BSSI_M_R2), Economic Sentiment Indicator (BS-ESI-I), adjusted for the season, to November 2026.

Both come from the European Commission's business and consumer surveys. They are snapshots; the scheduled job updates `data/` only.

Licence: Eurostat allows reuse, commercial or not, with credit (https://ec.europa.eu/eurostat/help/copyright-notice). This dataset is CC BY 4.0. Neither Eurostat nor the Commission is responsible for the result.

Changes made: the two joined into one row per country and month, for months with a consumer figure (sentiment goes back further for some countries); the older make-up of the euro area left out; Greece coded GR. No figure altered.
