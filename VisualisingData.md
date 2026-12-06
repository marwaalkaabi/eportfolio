# Visualising Data Module

## Module Overview

This portfolio records work across Units 1–7 of Visualising Data at the University of Essex Online. It includes a published discussion contribution and AI-assisted practical analyses prepared for this portfolio. The evidence images show the actual outputs of the analyses. The data and code used for the practical work are described under [Reproducibility](#reproducibility).

## Unit 1 – Principles of Data Visualisation

### What I Learned

The historical S&P 500 tax-rate graphic uses horizontal position for effective tax rate and circle size for company market capitalisation. Separating these two encodings helps answer two different questions: which companies had lower rates, and which companies were larger. A sorted bar chart makes comparisons among a small set of selected companies easier, while the original interactive graphic provides industry and company context.

The published combined rate for 2007–2012 was 29.1%. Selected examples included Amazon at 6%, Verizon at 9%, Apple at 14% and Google at 17%. Energy companies featured prominently by **absolute tax paid**, which is a separate measure from rate. Credits, deductions and the location or timing of earnings can affect effective rates. The chart cannot establish which factor explains a specific company's result. It also reports unavailable individual rates for some firms with losses, so missing rates need their own category.

### Skills Developed

Comparing marks and visual channels, selecting a chart for a comparison task, and distinguishing a rate from an absolute amount.

### Evidence

![Selected historical corporate effective tax rates and combined benchmark](visualising-data/unit-1.png)

Bostock, M., Ericson, M., Leonhardt, D. and Marsh, B. (2013) *Across U.S. Companies, Tax Rates Vary Greatly*. The New York Times. [Graphic reproduced in the Visualisation for ML lecture](https://media.neurips.cc/Conferences/NIPS2018/Slides/Visualization_for_ML.pdf).

## Unit 2 – Principles of Data Visualisation and Collaborative Discussion

### What I Learned

My initial forum post compared two decision tasks: finding a low fare and discovering where an airline flies. The comparison below summarises the design evaluation from that discussion. Airline prices and interfaces change over time.

| Aspect | Ryanair Fare Finder | easyJet Route Map |
| --- | --- | --- |
| Attributes | Departure, destination, dates and fare | Airports, destinations and route availability |
| Main task | Find and compare offers | Explore destinations and connections geographically |
| Marks and channels | Cards, labels and price numerals organised for scanning | Airport points and route connections placed geographically |
| Colour | Brand accents highlight important controls and offers | Orange accents draw attention to airports and interface controls |
| Strength | Price is easy to find across offers | Geographic context helps users discover routes |
| Limitation | Fare comparison needs consistent dates and inclusions | A map alone makes side-by-side fare comparison difficult |
| Design improvement | Show dates and baggage assumptions alongside each fare | Allow routes to be pinned in a linked comparison panel |

### Skills Developed

Translating user goals into comparison and exploration tasks, and relating interface marks to those tasks.

### Evidence

The initial comparison and a follow-up explaining route selection and fare details were posted in the course forum. The figure below is an original illustration of the two design patterns using example prices.

![Original fare-first and route-first comparison diagram](visualising-data/unit-2.png)

Sources: [Ryanair Fare Finder](https://www.ryanair.com/gb/en/fare-finder), [easyJet Route Map](https://www.easyjet.com/en/routemap) and Munzner, T. (2014) *Visualization Analysis and Design*. CRC Press.

## Unit 3 – Data Visualisation Activities

### What I Learned

The practical exercise uses the 234 vehicle records in the ggplot2 mpg dataset. A scatterplot shows engine displacement against highway fuel economy and uses colour to distinguish drive types. The fitted lines show a downward relationship within the displayed groups, while the points reveal overlap and exceptions hidden by the fitted trends. The group-specific lines should only be read over the observed displacement range.

The discussion follow-up addresses a peer's point about hover. Hover works for quick inspection, while a selectable route card can keep details visible for touch and keyboard users. For comparison, cards should share the same date and fare assumptions. A second feedback note addresses the group design question: filtering by an origin can reduce clutter, while a visible destination list preserves options for travellers who are still exploring. These are portfolio notes and no peer replies were posted as part of this update.

### Skills Developed

Mapping continuous and categorical variables to different channels, interpreting grouped trends, and evaluating accessible interactions.

### Evidence

![Scatterplot and fitted lines for highway fuel economy by drive type](visualising-data/unit-3.png)

The seminar concepts are demonstrated using Python and the original ggplot2 teaching dataset. [R for Data Science, Data visualisation](https://r4ds.hadley.nz/data-visualize).

## Unit 4 – Reading, Organising and Writing Data

### What I Learned

The import exercise takes separate wide tables of reported cases and population. Reshaping each table into country–year records makes the observation unit explicit. A one-to-one join on country and year produced six rows. Each rate uses the matching population for its country and year, and re-importing the exported CSV reproduced the tidy table.

The discussion synthesis returns to the original distinction between comparing fares and exploring destinations. It incorporates feedback on tooltips, comparable prices and accessible controls. The proposal is to keep the route map as an overview, let users select a route with a visible control, and show selected routes side by side in a panel. Each row should give the same fare basis, travel date and baggage conditions. A persistent panel helps compare more than one route without asking users to remember disappearing tooltips. The trade-off is screen space, especially on phones, where a collapsible panel can keep the map usable. This synthesis is documented here as a portfolio activity.

### Skills Developed

Reshaping and joining data, validating key uniqueness, verifying CSV output, and synthesising feedback into a design proposal.

### Evidence

![Country-year rates calculated after reshaping and joining the cases and population tables](visualising-data/unit-4.png)

[Exported tidy CSV](visualising-data/unit-4-tidy-output.csv). Discussion design reference: [WCAG 2.2](https://www.w3.org/TR/WCAG22/).

## Unit 5 – Data Transformation, Exploratory Analysis and Plotly

### What I Learned

The departure-delay exercise grouped the 2013 New York City flights by month and compared the mean with the median. The data contain 336,776 scheduled records and 328,521 observed departure-delay values. The mean is consistently above the median in the figure, which is consistent with long positive delays pulling up the average. Missing delay values were excluded from the summaries and the observed counts were retained.

The Plotly exercise compares a regression view with a PCA score view using 900 sampled flights with complete values. A fitted line makes the distance–air-time trend easy to see. A scatterplot also shows exceptions that a line alone would hide. Colour in the PCA view shows arrival delay on a continuous scale, and hover gives readers access to individual point values.

### Skills Developed

Aggregating and checking missingness, distinguishing typical values from averages affected by large delays, and designing interactive regression and PCA views.

### Evidence

![Monthly departure-delay summaries and a regression view of flight distance and air time](visualising-data/unit-5.png)

[Interactive Plotly result](https://marwaalkaabi.github.io/eportfolio/visualising-data/unit-5-plotly.html) · [HTML source](visualising-data/unit-5-plotly.html)

## Unit 6 – Visualising Classification Models

### What I Learned

The classification practical uses two distinct datasets. The Smarket logistic regression trained on observations before 2005 and predicted market direction on the 2005 holdout from two lagged returns. It achieved 56.0% accuracy and ROC AUC of 0.558, indicating weak discrimination. The Carseats decision tree predicted whether sales exceeded eight units of the dataset's sales scale, excluding sales itself from the inputs. It achieved 78.0% accuracy and ROC AUC of 0.786 on its stratified holdout. These scores describe separate problems and cannot establish that the tree is the better algorithm on a common task.

### Skills Developed

Designing a time-based holdout, avoiding target leakage, using ROC curves to interpret ranking, and using confusion matrices to inspect errors at the decision threshold.

### Evidence

![Held-out ROC curves for the Smarket logistic regression and Carseats decision tree](visualising-data/unit-6.png)

[Held-out confusion matrices](visualising-data/unit-6-confusion.png)

## Unit 7 – Visualising Dimensionality Reduction and Clustering

### What I Learned

The USArrests practical standardised four variables before PCA and clustering. The first two components explained approximately 62.0% and 24.7% of variance. The score plot displays the projection of k-means groups fitted in the full standardised four-variable space. With three groups the run assigned 16, 20 and 14 states. Ward hierarchical clustering gives a second view and shows the linkage distances at which groups merge. The clusters are descriptive and can change with the number of groups, the scaling or the linkage method.

### Skills Developed

Standardising features before distance-based analysis, interpreting explained variance, and comparing a projected cluster plot with a dendrogram.

### Evidence

![USArrests PCA scores coloured by k-means group and Ward hierarchical dendrogram](visualising-data/unit-7.png)

## Reproducibility

[Python source for the practical outputs](visualising-data/exercises.py). Run it with the path to a folder containing the CSV files below. The practical illustrations for the R seminar topics were run in Python using the corresponding public teaching datasets.

| Dataset | CSV files |
| --- | --- |
| ggplot2 | [mpg](https://vincentarelbundock.github.io/Rdatasets/csv/ggplot2/mpg.csv) |
| tidyr | [table4a](https://vincentarelbundock.github.io/Rdatasets/csv/tidyr/table4a.csv), [table4b](https://vincentarelbundock.github.io/Rdatasets/csv/tidyr/table4b.csv) |
| nycflights13 | [flights](https://vincentarelbundock.github.io/Rdatasets/csv/nycflights13/flights.csv) |
| ISLR | [Smarket](https://vincentarelbundock.github.io/Rdatasets/csv/ISLR/Smarket.csv), [Carseats](https://vincentarelbundock.github.io/Rdatasets/csv/ISLR/Carseats.csv) |
| R datasets | [USArrests](https://vincentarelbundock.github.io/Rdatasets/csv/datasets/USArrests.csv) |

James, G., Witten, D., Hastie, T. and Tibshirani, R. (2021) *An Introduction to Statistical Learning with Applications in R*. 2nd edn. Springer.
