"""Synthetic tunnel data -> cleaning -> ML -> vision + neural network -> 3D GIFs.
The source paper is a review with no dataset, so every number here is simulated."""
import json
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from scipy import ndimage
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score

rng = np.random.default_rng(42)
N = 3000
SENSORS = ["strain_ue", "vibration_mms", "temp_c", "humidity_pct", "settlement_mm"]

def make_data():
    X = rng.normal([120, 2.0, 22, 65, 3.0], [15, 0.4, 2, 6, 0.6], (N, 5))
    y = (rng.random(N) < 0.08).astype(int)
    X[y == 1] += rng.normal([45, 1.2, 0, 4, 2.2], [15, 0.5, 1, 3, 0.8], (y.sum(), 5))
    df = pd.DataFrame(X, columns=SENSORS)
    df["damage"] = y
    for c in SENSORS:  # inject dropouts and spikes
        df.loc[rng.choice(N, 40, replace=False), c] = np.nan
        df.loc[rng.choice(N, 5, replace=False), c] = 9999
    return df

def clean(df):
    df = df.copy()
    df[SENSORS] = df[SENSORS].mask(df[SENSORS] > 1000)
    return df

def crack_images(n=1600, s=24):
    imgs = rng.normal(0.6, 0.08, (n, s, s)); y = rng.integers(0, 2, n)
    for i in np.where(y == 1)[0]:
        col = rng.integers(4, s - 4)
        for r in range(s):
            col = int(np.clip(col + rng.integers(-1, 2), 1, s - 2))
            imgs[i, r, col] -= rng.uniform(0.15, 0.4)
    return imgs, y

def edges(imgs):  # computer vision: smooth + Sobel gradients
    out = []
    for im in imgs:
        g = ndimage.gaussian_filter(im, 0.6)
        out.append(np.r_[np.abs(ndimage.sobel(g, 1)).ravel(), g.ravel()])
    return np.array(out)

def score(y, p):
    return {"accuracy": round(float(accuracy_score(y, p)), 3), "f1": round(float(f1_score(y, p)), 3)}

def models(df):
    tr, te = train_test_split(df, test_size=0.25, stratify=df.damage, random_state=1)
    med = tr[SENSORS].median()
    Xtr, Xte = tr[SENSORS].fillna(med), te[SENSORS].fillna(med)
    rf = RandomForestClassifier(150, random_state=1).fit(Xtr, tr.damage)
    iso = IsolationForest(contamination=0.08, random_state=1).fit(Xtr)
    imgs, y = crack_images()
    a, b, ya, yb = train_test_split(edges(imgs), y, test_size=0.25, random_state=1)
    net = MLPClassifier((128, 64, 32), max_iter=300, random_state=1).fit(a, ya)
    metrics = {"Random forest": score(te.damage, rf.predict(Xte)),
               "Isolation forest": score(te.damage, (iso.predict(Xte) == -1).astype(int)),
               "Crack neural net": score(yb, net.predict(b))}
    return metrics, dict(zip(SENSORS, rf.feature_importances_.round(3).tolist()))

def spin(name, draw, figsize=(5, 4)):
    fig = plt.figure(figsize=figsize, dpi=80)
    ax = fig.add_subplot(projection="3d"); draw(ax)
    FuncAnimation(fig, lambda k: ax.view_init(22, k * 10), frames=36).save(name, writer=PillowWriter(fps=10))
    plt.close(fig)

def tunnel(ax):
    t, z = np.meshgrid(np.linspace(0, np.pi, 40), np.linspace(0, 30, 60))
    strain = 120 + 60 * np.exp(-((z - 18) ** 2 / 8 + (t - 1.9) ** 2 / .2))
    ax.plot_surface(4 * np.cos(t), z, 4 * np.sin(t), facecolors=plt.cm.turbo((strain - 120) / 60), shade=False)
    ax.set_title("Digital twin: simulated strain hotspot")

def layers(ax):
    u, v = np.mgrid[0:2 * np.pi:30j, 0:np.pi:16j]
    for r, c, n in [(3, "tab:blue", "AI"), (2, "tab:green", "ML"), (1, "tab:red", "DL")]:
        ax.plot_wireframe(r * np.cos(u) * np.sin(v), r * np.sin(u) * np.sin(v), r * np.cos(v), color=c, alpha=.45, label=n)
    ax.legend(); ax.set_title("AI contains ML contains DL")

def architecture(ax):
    names = ["Physical tunnel", "IoT sensors", "Data cleaning", "Virtual model", "AI analytics", "Decision"]
    a = np.linspace(0, 2 * np.pi, 7)
    ax.plot(np.cos(a), np.sin(a), a / 3, "k--")
    for i, n in enumerate(names):
        ax.scatter(np.cos(a[i]), np.sin(a[i]), a[i] / 3, s=150); ax.text(np.cos(a[i]), np.sin(a[i]), a[i] / 3 + .15, n, fontsize=8)
    ax.set_axis_off(); ax.set_title("Digital twin data loop")

def main():
    raw = make_data(); df = clean(raw)
    df.to_csv("sensor_data.csv", index=False)
    metrics, imp = models(df)
    json.dump({"metrics": metrics, "importance": imp}, open("results.json", "w"), indent=1)

    def scatter(ax):
        for k, c, n in [(0, "tab:blue", "normal"), (1, "tab:red", "damage")]:
            d = df[df.damage == k]
            ax.scatter(d.strain_ue, d.vibration_mms, d.settlement_mm, s=5, c=c, label=n)
        ax.set_xlabel("strain"); ax.set_ylabel("vibration"); ax.set_zlabel("settlement"); ax.legend()

    def bars(ax):
        for i, (n, m) in enumerate(metrics.items()):
            ax.bar3d([i, i], [0, 1], [0, 0], .5, .5, [m["accuracy"], m["f1"]], color=f"C{i}")
        ax.set_xticks(range(3)); ax.set_xticklabels(["RF", "IsoF", "Net"]); ax.set_yticks([0, 1]); ax.set_yticklabels(["acc", "F1"])

    for name, fn in [("tunnel_twin", tunnel), ("ai_ml_dl", layers), ("dt_loop", architecture),
                     ("sensors_3d", scatter), ("model_scores", bars)]:
        spin(name + ".gif", fn)
    print(metrics, imp)

if __name__ == "__main__":
    main()
