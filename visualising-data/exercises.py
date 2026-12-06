"""Generate portfolio evidence using public teaching datasets.

Run: python exercises.py DATA_DIR
Use the Rdatasets CSV files referenced in the module page.
Dependencies: matplotlib, numpy, pandas, scipy, scikit-learn, plotly.
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.cluster import KMeans
from sklearn.compose import ColumnTransformer
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import ConfusionMatrixDisplay, RocCurveDisplay, accuracy_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("data", type=Path)
args = parser.parse_args()
output = Path(__file__).resolve().parent

plt.rcParams.update({"figure.dpi": 125, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titleweight": "bold"})
blue, orange, grey = "#17618a", "#bc5225", "#52657a"

def load(name):
    return pd.read_csv(args.data / f"{name}.csv").set_index("rownames")

def save(fig, unit, source):
    fig.text(0.025, 0.02, source, fontsize=9, color=grey)
    fig.tight_layout(rect=(0, 0.06, 1, 0.94))
    fig.savefig(output / f"unit-{unit}.png", dpi=125, facecolor="white")
    plt.close(fig)

# Unit 1. Selected historical rates and the published combined benchmark.
fig, ax = plt.subplots(figsize=(8.4, 3.8))
rates = pd.Series({"Amazon": 6, "Verizon": 9, "Apple": 14, "Google": 17})
ax.barh(rates.index, rates, color=blue)
ax.invert_yaxis()
ax.bar_label(ax.containers[0], labels=[f"{v}%" for v in rates], padding=5)
ax.axvline(29.1, ls="--", color=orange, label="Combined S&P 500 rate: 29.1%")
ax.set(xlim=(0, 35), xlabel="Effective tax rate (%)",
       title="Selected corporate effective tax rates, 2007–2012")
ax.legend(loc="lower right", frameon=False)
save(fig, 1, "Source: Bostock et al., The New York Times (2013), based on S&P Capital IQ.")

# Unit 2. An original visual comparison of emphasis in the two interfaces.
fig, (fare, route) = plt.subplots(1, 2, figsize=(8.4, 3.8))
fare.barh(["Route A", "Route B", "Route C"], [29, 43, 52], color=blue)
fare.invert_yaxis()
fare.bar_label(fare.containers[0], labels=["£29", "£43", "£52"], padding=4)
fare.set(xlim=(0, 64), xlabel="Illustrative one-way fare", title="Fare-first comparison")
for label, xy in {"Origin": (0.12, .47), "A": (.72, .81), "B": (.88, .54), "C": (.68, .22)}.items():
    x, y = xy
    if label != "Origin":
        route.plot([.12, x], [.47, y], color=orange, linewidth=1.7)
    route.scatter(x, y, color=orange, zorder=5)
    route.annotate(label, xy, xytext=(6, 5), textcoords="offset points")
route.set(xlim=(0, 1), ylim=(0, 1), title="Route-first exploration")
route.axis("off")
save(fig, 2, "Original diagram of the two design patterns. Routes and fares are illustrative.")

# Unit 3. Compare visual encodings and fit separate exploratory trends.
mpg = load("mpg")
fig, (left, right) = plt.subplots(1, 2, figsize=(9, 4))
for label, group in mpg.groupby("drv"):
    left.scatter(group.displ, group.hwy, s=19, alpha=.68, label=label)
    coefficients = np.polyfit(group.displ, group.hwy, 1)
    grid = np.linspace(group.displ.min(), group.displ.max(), 30)
    right.plot(grid, np.polyval(coefficients, grid), label=label)
left.set_title("Individual vehicles by drive type")
right.set_title("Linear trend by drive type")
for panel in (left, right):
    panel.set(xlabel="Engine displacement (litres)", ylabel="Highway fuel economy (mpg)")
    panel.legend(title="Drive", frameon=False)
save(fig, 3, "Source: ggplot2 mpg dataset, 234 observations. Lines are descriptive fits.")

# Unit 4. Reshape wide data, validate the join and check an export round trip.
def reshape(name, value):
    return (load(name).melt(id_vars="country", var_name="year", value_name=value)
            .astype({"year": int}))

cases = reshape("table4a", "cases")
population = reshape("table4b", "population")
tidy = cases.merge(population, on=["country", "year"], validate="one_to_one")
assert len(tidy) == 6 and (tidy.population > 0).all()
tidy["rate"] = tidy.cases / tidy.population * 10000
tidy.to_csv(output / "unit-4-tidy-output.csv", index=False)
pd.testing.assert_frame_equal(pd.read_csv(output / "unit-4-tidy-output.csv"), tidy)
fig, ax = plt.subplots(figsize=(8.4, 3.8))
for country, group in tidy.groupby("country"):
    ax.plot(group.year, group.rate, marker="o", label=country)
ax.ticklabel_format(axis="x", useOffset=False, style="plain")
ax.set(xticks=[1999, 2000], xlabel="Year", ylabel="Reported cases per 10,000",
       title="Country-year rates after reshaping and joining")
ax.legend(frameon=False)
save(fig, 4, "Source: tidyr table4a and table4b, R for Data Science teaching example.")

# Unit 5. Summarise flights and compare an interactive regression with PCA.
from plotly import graph_objects as go
from plotly.subplots import make_subplots

flights = load("flights")
monthly = flights.groupby("month").dep_delay.agg(["size", "count", "median", "mean"])
complete = flights[["distance", "air_time", "dep_delay", "arr_delay"]].dropna()
sample = complete.sample(900, random_state=42)
pcs = PCA(n_components=2).fit_transform(StandardScaler().fit_transform(sample))
fit = np.polyfit(sample.distance, sample.air_time, 1)
grid = np.linspace(sample.distance.min(), sample.distance.max(), 100)
interactive = make_subplots(rows=1, cols=2, subplot_titles=("Distance and air time", "Standardised flight PCA"))
interactive.add_trace(go.Scatter(x=sample.distance, y=sample.air_time, mode="markers",
                                 name="Flights", marker={"opacity": .55}), row=1, col=1)
interactive.add_trace(go.Scatter(x=grid, y=np.polyval(fit, grid), name="Linear fit"), row=1, col=1)
interactive.add_trace(go.Scatter(x=pcs[:, 0], y=pcs[:, 1], mode="markers", name="PC scores",
                                 marker={"color": sample.arr_delay, "colorscale": "Viridis"}), row=1, col=2)
interactive.update_xaxes(title_text="Distance (miles)", row=1, col=1)
interactive.update_yaxes(title_text="Air time (minutes)", row=1, col=1)
interactive.update_xaxes(title_text="PC1", row=1, col=2)
interactive.update_yaxes(title_text="PC2", row=1, col=2)
interactive.write_html(output / "unit-5-plotly.html", include_plotlyjs="cdn")
fig, (left, right) = plt.subplots(1, 2, figsize=(9, 4))
left.plot(monthly.index, monthly["median"], marker="o", label="Median")
left.plot(monthly.index, monthly["mean"], marker=".", label="Mean")
left.set(xlabel="Month", ylabel="Departure delay (minutes)", title="Monthly delays")
left.legend(frameon=False)
right.scatter(sample.distance, sample.air_time, s=11, alpha=.32, color=blue)
right.plot(grid, np.polyval(fit, grid), color=orange)
right.set(xlabel="Distance (miles)", ylabel="Air time (minutes)", title="Flight distance and air time")
save(fig, 5, "Source: nycflights13. Monthly data omit missing delays. Regression display uses 900 flights.")
print("Unit 5 rows:", len(flights), "observed departures:", int(monthly["count"].sum()))

# Unit 6. Preserve the time split for Smarket and use a separate tree dataset.
market = load("Smarket")
features = ["Lag1", "Lag2"]
past = market.Year < 2005
logistic = LogisticRegression(C=1e6).fit(market.loc[past, features], market.loc[past, "Direction"])
test_x, test_y = market.loc[~past, features], market.loc[~past, "Direction"]
scores = logistic.predict_proba(test_x)[:, list(logistic.classes_).index("Up")]

seats = load("Carseats")
seat_y = seats.Sales.gt(8).astype(int)
seat_x = seats.drop(columns="Sales")
x_train, x_test, y_train, y_test = train_test_split(seat_x, seat_y, test_size=.25,
                                                   random_state=42, stratify=seat_y)
categories = x_train.select_dtypes(include="object").columns.tolist()
encoder = ColumnTransformer([("categorical", OneHotEncoder(handle_unknown="ignore"), categories)],
                            remainder="passthrough")
tree = make_pipeline(encoder, DecisionTreeClassifier(max_depth=4, random_state=42))
tree.fit(x_train, y_train)
tree_scores = tree.predict_proba(x_test)[:, 1]
fig, (left, right) = plt.subplots(1, 2, figsize=(9, 4))
for panel, labels, prediction, name, positive in [
    (left, test_y, scores, "Smarket: logistic regression", "Up"),
    (right, y_test, tree_scores, "Carseats: decision tree", 1),
]:
    RocCurveDisplay.from_predictions(labels, prediction, name=name, pos_label=positive, ax=panel)
    panel.plot([0, 1], [0, 1], "--", color=grey, linewidth=1)
    panel.set_title(name)
save(fig, 6, "Source: ISLR Smarket and Carseats datasets. Performance is shown on separate test sets.")
fig, (left, right) = plt.subplots(1, 2, figsize=(8.4, 3.7))
ConfusionMatrixDisplay.from_predictions(test_y, logistic.predict(test_x), colorbar=False, ax=left)
ConfusionMatrixDisplay.from_predictions(y_test, tree.predict(x_test), colorbar=False, ax=right)
left.set_title("Smarket held-out days")
right.set_title("Carseats held-out records")
save(fig, "6-confusion", "Source: ISLR Smarket and Carseats test splits. Carseats: 1 means sales above 8.")
print("Unit 6 AUC:", roc_auc_score(test_y.eq("Up"), scores), roc_auc_score(y_test, tree_scores))
print("Unit 6 accuracy:", accuracy_score(test_y, logistic.predict(test_x)), accuracy_score(y_test, tree.predict(x_test)))

# Unit 7. Standardise the features before PCA and distance-based clustering.
arrests = load("USArrests")
scaled = StandardScaler().fit_transform(arrests)
pca = PCA(n_components=2)
coordinates = pca.fit_transform(scaled)
kmeans = KMeans(n_clusters=3, n_init=30, random_state=42).fit(scaled)
fig, (left, right) = plt.subplots(1, 2, figsize=(11, 4.9))
for cluster in range(3):
    mask = kmeans.labels_ == cluster
    left.scatter(*coordinates[mask].T, label=f"Cluster {cluster + 1}")
variance = pca.explained_variance_ratio_
left.set(xlabel=f"PC1 ({variance[0]:.0%})", ylabel=f"PC2 ({variance[1]:.0%})",
         title="PCA projection of k-means groups")
left.legend(frameon=False)
dendrogram(linkage(scaled, method="ward"), labels=arrests.index.to_list(),
           truncate_mode="lastp", p=10, leaf_font_size=8, ax=right)
right.set(title="Ward hierarchical clustering", ylabel="Linkage distance")
save(fig, 7, "Source: R datasets USArrests, 50 states. K-means fitted in the four-feature space.")
print("Unit 7 variance:", variance, "cluster sizes:", np.bincount(kmeans.labels_))
