# Project brief

## Background

House prices in England and Wales have gone through several shocks in the last ten years: the pandemic, the stamp duty holiday (July 2020 to September 2021), and the rise in Bank Rate from 0.1% in December 2021 to 5.25% in August 2023. National headlines usually report one average figure, which hides large differences between regions, property types and London boroughs.

This project uses HM Land Registry Price Paid Data, which records every residential sale registered in England and Wales, to look at those differences in detail.

## Audience

The analysis is written for someone who needs to understand local housing market trends without working with the raw data themselves, for example a housing or planning analyst at a local authority, a mortgage lender's market insight team, or a property investment researcher.

## Business questions

1. How have median prices changed in London compared with the rest of England and Wales since 2016?
2. Which London boroughs have seen the fastest and slowest price growth?
3. What happened to sales volumes during the stamp duty holiday and after the 2022-23 interest rate rises?
4. How big is the new-build price premium, and does it vary by region?
5. How has price growth differed between leasehold flats and freehold houses?

## Scope

In scope:

- Sales in England and Wales from 1 January 2016 to 31 December 2025 (about 10.2 million rows).
- Standard market sales (PPD category A) of houses and flats for price analysis. Category B sales are kept in the data but analysed separately.
- Analysis at region, county, district (local authority) and postcode district level.

Out of scope:

- Scotland and Northern Ireland, which are not covered by HM Land Registry.
- Individual addresses. The pipeline drops house numbers and street names, because the analysis is about areas, not specific properties.
- Rental prices and price predictions for individual homes.

## Approach

1. Python pipeline that downloads the yearly files, cleans them and flags non-market sales (week 2).
2. PostgreSQL database with a star schema for analysis queries (week 3).
3. Python analysis of trends and seasonality, with a simple forecast (week 4).
4. Power BI dashboard for the audience above (week 5).
5. A one-page findings summary (week 6).

## Key data decisions

These come from the first look at the 2024 file (`notebooks/01_first_look.ipynb`):

- Only category A sales are used for price statistics. Category B (repossessions, buy-to-let and company purchases) made up 18% of 2024 sales and has a much lower median price (£215k compared with £291k).
- Property type O (Other) is excluded. Every type O sale is category B, and the most expensive sales in the data are commercial or bulk deals of up to £180 million.
- Sales under £10,000 are excluded as errors or non-market transfers.
- The median is used rather than the mean, because a small number of very large sales pulls the mean up (£400k mean against a £280k median in 2024).

## Deliverables

- A public GitHub repository with the pipeline, SQL, notebooks and tests
- A Power BI dashboard with an overview page, a regional and borough drill-down, and a comparison page
- A one-page summary of findings for a non-technical reader
