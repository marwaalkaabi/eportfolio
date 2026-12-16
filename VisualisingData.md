# Visualising Data Module

## Module Overview

This portfolio records work across Units 1–12 of Visualising Data at the University of Essex Online. It includes a published discussion contribution and AI-assisted practical analyses prepared for this portfolio. The evidence images show the actual outputs of the analyses. The data and code used for the practical work are described under [Reproducibility](#reproducibility).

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

## Unit 8 – Data Visualisation with Python

### What I Learned

The same flight hierarchy can support two different questions. An interactive sunburst shows how the total is divided by origin airport and then by carrier. The outer ring retains the parent airport's context, and users can click to inspect a branch. Comparing similarly sized arcs across branches is difficult, particularly with many carrier labels. I used a sorted horizontal bar chart as the static alternative because all bars start at a common baseline and can be compared directly. The static chart intentionally shows the eight largest combinations and loses the hierarchy shown in the interactive version.

The programming assessment also explored class imbalance and the value of metrics beyond accuracy. The assessment materials are recorded separately from this public exercise.

### Skills Developed

Comparing hierarchical and common-baseline charts, communicating subset selection, and matching an interactive control to a particular analysis task.

### Evidence

![Sorted static comparison of the eight busiest airport and carrier combinations](visualising-data/unit-8.png)

[Interactive sunburst HTML](visualising-data/unit-8-sunburst.html) · [Plotly sunburst documentation for R](https://plotly.com/r/sunburst-charts/). The published example was generated with Plotly in Python.

## Unit 9 – Designing a Dashboard

### What I Learned

The Plotly development activity used the course's historical blood-pressure dataset. Two completed tasks were calculating the mean systolic and diastolic values by ISO group and assigning a descriptive flag where mean systolic pressure was at least 130 mmHg. There were 200 groups with a mean systolic value. The resulting chart shows 34 at or above the exercise threshold and 166 below it. This is a count of ISO groups after aggregation and does not estimate individual prevalence or diagnosis.

For the dashboard design draft, the audience is an airport operations planning team comparing departure delays across New York airports. The proposed analytical dashboard puts data coverage and headline measures at the top, then a monthly trend and delay distribution for context. Airport comparisons and a heatmap help locate periods that warrant investigation. The carrier detail belongs beneath the charts so that comparisons can be investigated without losing the overview. This is a design draft using the public nycflights13 teaching dataset for the prototype.

### Skills Developed

Aggregating data before classification, identifying a dashboard audience, defining key measures and sketching the order of information.

### Evidence

![Wireframe showing airport filters, metrics, chart placement and the detail section](visualising-data/unit-9-wireframe.png)

[Blood-pressure exercise output showing the aggregated split](visualising-data/unit-9.png)

## Unit 10 – Introduction to Tableau

### What I Learned

March had the highest subscription rate, while July had the most subscriptions. This distinction matters when choosing between measures of response and volume.

### Skills Developed

Four worksheets were created in Tableau Public Web Authoring. The charts use two separate CSV sources.

The bank sample contains 500 campaign records from March to November 2010. The Period field includes the month number so that Tableau displays months in chronological order.

### 01   Monthly subscription rate across nine months

![01   Monthly subscription rate across nine months](visualising-data/Unit10_Trend.jpg)

Subscribed Flag equals 1 for a subscription and 0 otherwise. Multiplying its average by 100 gives the percentage for each month. March had the highest rate at 67.19% (43 of 64). July had the largest number of subscriptions (49 of 74), despite its slightly lower rate of 66.22%.

Across all records, the rate was 272 / 500 = 54.4%. Summing monthly percentages would give a meaningless total. The sample covers part of one year and cannot establish recurring seasonality.

### 02   Bank subscriptions by occupation

![02   Bank subscriptions by occupation](visualising-data/Unit10_Jobs.jpg)

Sorting SUM(Subscribed Flag) in descending order puts administrative occupations first with 90 subscriptions. Technicians accounted for 51 and retired customers for 42. The ranking measures volume. Comparing response rates would also require the record count for each occupation.

### 03   Superstore sales by category

![03   Superstore sales by category](visualising-data/Unit10_Sales.jpg)

The training source contains 9,994 order lines. Placing Category on Rows and SUM(Sales) on Columns produces three bars. Technology led with $836,154, ahead of Furniture ($742,000) and Office Supplies ($719,047). Labels show rounded US dollars.

The two worksheets use the same chart type but different measures. Reading the axis and title together distinguishes a count of positive outcomes from a monetary total.

### 04   Superstore profit by market and region

![04   Superstore profit by market and region](visualising-data/Unit10_Markets.jpg)

A Market field prepared before import groups East with South and West with Central. Nesting Region within Market in Tableau preserves each regional contribution. The West recorded the highest profit ($108,418), while Central recorded the lowest ($39,706).

Using unrounded values, West and Central totalled $148,124.81 and East and South totalled $138,272.21. Their sum matches the source profit of $286,397.02. The pairs are practice groups, not official divisions.

### Interface and formatting

The screenshots show the data pane, field placement, mark types, labels and sorting. The monthly line preserves time order. The bars use descending order for comparisons of magnitude.

### Distribution and publishing

The workbook remained unpublished. The four screenshots preserve the web views for review. 

### Data sources

Tableau (2021) [Sample - Superstore.xls](https://www.tableau.com/sites/default/files/2021-05/Sample%20-%20Superstore.xls), Orders worksheet. Customer names and identifiers were excluded from the training extract.
Moro, S., Rita, P. and Cortez, P. (2014) Bank Marketing. UCI Machine Learning Repository. https://doi.org/10.24432/C5K306 (CC BY 4.0). A 500-record subset was used.

### Additional Python exercise – airport delays

The portfolio practical demonstrates the concepts of grouping, sorting and formatting. I grouped observed departure delays by airport and sorted by mean delay. Newark (EWR) averaged 15.1 minutes, JFK averaged 12.1 minutes and LaGuardia (LGA) averaged 10.3 minutes. The corresponding medians were −1, −1 and −3 minutes. The gap between the mean and median explains why the dashboard should show a distribution alongside its summary. Direct axis labels make the units clear, and different marks distinguish means and medians.

![Airport departure delays as sorted mean bars and median markers](visualising-data/unit-10.png)

## Unit 11 – Designing a Dashboard

[Open the interactive bank dashboard](https://marwaalkaabi.github.io/eportfolio/visualising-data/Unit11_Bank.html) · [View the HTML file](visualising-data/Unit11_Bank.html)

### What I learned

The Tableau dashboard brings together the monthly trend from Unit 10, a distribution of age, subscription rates by occupation and a heatmap of contact channels. Each view uses the same 500 campaign records from March to November 2010.

### 01   Tableau Web Authoring  /  All nine months

![01   Tableau Web Authoring  /  All nine months](visualising-data/Unit11_Overview.jpg)

The planning question is whether the busiest month also had the strongest response. March led on rate, with 43 subscriptions from 64 records (67.19%). July led on volume, with 49 from 74 (66.22%). Across the sample, 272 of 500 records resulted in a subscription (54.4%).

The first layout squeezed the heatmap labels into narrow cells. Removing the separate colour legend made room for all 18 percentages. Direct labels allow the reader to check similar colours. The age chart shows record counts, while each of the other charts displays percentages.

Selecting July on the line filters the other three Tableau charts while preserving the monthly trend. The seven visible age groups total 74 records. The eighth group, ages 88 to 97, has no observations in July.

### 02   Tableau Web Authoring  /  July selected

![02   Tableau Web Authoring  /  July selected](visualising-data/Unit11_July_Filter.jpg)

The cellular rate was 70.31% (45 of 64), compared with 40% (4 of 10) for telephone. These groups differ in size and may differ in customer characteristics. The comparison alone cannot establish that changing the contact channel would improve results.

Which occupation deserves attention? Services and unemployed both show 100%, based on four and one records respectively. Administrative workers contributed 16 subscriptions from 28 records. This is why the companion HTML view includes a table with counts alongside rates.

Source: Moro, S., Rita, P. and Cortez, P. (2014) Bank Marketing. UCI Machine Learning Repository. https://doi.org/10.24432/C5K306 (CC BY 4.0). Sampled and grouped for this exercise.

### Design and testing

The Tableau action filters linked views. The separate [offline companion](visualising-data/Unit11_Bank.html) follows the Unit 9 layout with four headline measures, a channel filter, a month selector, a detail table and Reset. In this version the month selection changes the table only, keeping the full-period charts available for comparison. All 30 month and channel combinations were checked against the sample.

### Additional exercise – NYC departures in Plotly

The airport selector updates the measures and all four charts. A click on the monthly trend, or selection of a month from the equivalent dropdown, displays the carrier-level counts and late percentages for that month. The four plots are a trend line, a binned delay distribution, a bar comparison and a heatmap. The dashboard uses 336,776 scheduled records, including 328,521 with a reported departure delay. Among the observed records, 72,914 departures were at least 15 minutes late. Missing departure-delay records are excluded from late-rate denominators and remain visible in the coverage figures.

#### Skills developed

Coordinating filters and chart actions, retaining an accessible dropdown equivalent, and linking summary indicators to an operational drill-down.

#### Evidence

![Four dashboard charts generated from the NYC departure data](visualising-data/unit-11.png)

[Interactive dashboard on GitHub Pages](https://marwaalkaabi.github.io/eportfolio/visualising-data/unit-11-dashboard.html) · [Dashboard HTML file](visualising-data/unit-11-dashboard.html). This is a Plotly implementation of the course's dashboard interaction concepts. No Tableau workbook or Tableau Public publication is claimed.

## Unit 12 – Best Practice in Data Visualisation

### What I Learned

The dashboard review focused on whether the reader could trace the late percentage back to its denominator and use the chart actions without relying on mouse hover. The operational charts use consistent units and a clear 15-minute threshold. The dashboard shows missing-delay coverage separately, offers a month dropdown for the drill-down and reports observed counts for each carrier. A single year of historical data supports comparison within the sample. It does not support causal claims about particular airports or forecasts about current operations.

### Formative Reflection – VR and AR

In a future analytics role, I would consider augmented reality for a task where the location of an observation matters. For an airport operations team, a tablet view could place counts or alerts beside terminal zones while a supervisor is already inspecting the site. Seeing the information in its physical context could reduce the need to translate an airport map into a location. A virtual environment could be useful for rehearsal, such as reviewing how a gate disruption might affect surrounding areas before the team meets to discuss a response.

The current departure dashboard serves a different type of work. Comparing monthly rates or reading exact carrier counts is easier with labelled 2D charts and a table. I would retain that view for routine comparisons and introduce an immersive view only where spatial context changes a decision. An overlay should label its time window and data source, give a clear indication of stale or missing information and avoid obscuring surroundings.

I would test a prototype against the existing dashboard using the same route-finding and incident-review tasks. I would measure completion time, incorrect interpretations and how often users need assistance. The trial should also include an accessible desktop version for users who cannot use the headset or tablet interaction. I would expand the system only if it improved performance on a spatial task while keeping the information legible, accessible and safe to use.

### Evidence and Assessment Status

The linked dashboard and wireframe are portfolio evidence. The graded Dashboard Presentation and Individual Reflection are tracked separately. This entry records the formative AR/VR exercise and the dashboard review. It does not represent an audio recording, personal assessment reflection or submission to the learning platform.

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
