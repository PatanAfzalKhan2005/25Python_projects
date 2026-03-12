# ---------------- IMPORT SECTION ----------------
import tkinter as tk
from tkinter import messagebox

# ---------------- DATA SOURCE ----------------
WORDS = [
    # A
    "algorithm", "artificial", "agent", "analytics", "automation",
    # B
    "backpropagation", "bigdata", "bayesian", "binary", "bot",
    # C
    "computer", "classification", "clustering", "cloud", "cnn",
    # D
    "dataset", "deepLearning", "decisionTree", "dataMining", "deployment",
    # E
    "embedding", "epoch", "ensemble", "edgeComputing", "evaluation",
    # F
    "feature", "fuzzyLogic", "framework", "function", "forecasting",
    # G
    "gradient", "graph", "gpu", "gan", "generation",
    # H
    "heuristic", "hyperparameter", "hiddenLayer", "hardware", "hashing",
    # I
    "intelligence", "inference", "input", "iteration", "imageProcessing",
    # J
    "json", "jupyter", "join", "java", "jobScheduling",
    # K
    "knowledge", "kmeans", "kernel", "kfold", "keras",
    # L
    "learning", "logisticRegression", "loss", "label", "lambda",
    # M
    "machineLearning", "model", "matrix", "metadata", "monitoring",
    # N
    "neuralNetwork", "node", "normalization", "nlp", "network",
    # O
    "optimization", "output", "overfitting", "objectDetection", "oracle",
    # P
    "python", "prediction", "probability", "pipeline", "preprocessing",
    # Q
    "query", "quantization", "queue", "quality", "quantum",
    # R
    "regression", "reinforcement", "randomForest", "robotics", "recall",
    # S
    "supervised", "server", "search", "statistics", "simulation",
    # T
    "training", "tensor", "transformer", "testing", "tokenization",
    # U
    "unsupervised", "update", "utility", "userModel", "underfitting",
    # V
    "validation", "vector", "vision", "variance", "virtualization",
    # W
    "weight", "workflow", "webScraping", "warehouse", "wordEmbedding",
    # X
    "xgboost", "xaxis", "xml", "xor", "xception",
    # Y
    "yaml", "yield", "yolo", "yearlyModel", "ytest",
    # Z
    "zeroShot", "zscore", "ztest", "zoneMapping", "zbuffer"
]

# ---------------- AUTOCOMPLETE LOGIC ----------------

def get_suggestions(text):
    return [word for word in WORDS if word.lower().startswith(text.lower())]

# ---------------- ACTION FUNCTIONS ----------------

def on_key_release(event):
    typed_text = entry.get()
    listbox.delete(0, tk.END)

    if typed_text == "":
        return

    suggestions = get_suggestions(typed_text)

    for word in suggestions:
        listbox.insert(tk.END, word)

def fill_entry(event):
    selected = listbox.get(tk.ACTIVE)
    entry.delete(0, tk.END)
    entry.insert(0, selected)
    listbox.delete(0, tk.END)

# ---------------- GUI SECTION ----------------

root = tk.Tk()
root.title("Autocomplete System")
root.geometry("500x450")
root.configure(bg="#87B6BC")   # Main background

# Title
tk.Label(
    root,
    text="SMART AUTOCOMPLETE SYSTEM",
    font=("Arial", 15, "bold"),
    bg="#E8F5BD",
    fg="black",
    width=40,
    pady=10
).pack(pady=20)

# Entry box
entry = tk.Entry(
    root,
    font=("Arial", 13),
    width=30,
    bg="#EAEFEF",
    relief="flat"
)
entry.pack(pady=10)

entry.bind("<KeyRelease>", on_key_release)

# Suggestion list
listbox = tk.Listbox(
    root,
    width=35,
    height=10,
    font=("Arial", 12),
    bg="#DBCEA5",
    relief="flat"
)
listbox.pack(pady=10)

listbox.bind("<<ListboxSelect>>", fill_entry)

# Exit Button
tk.Button(
    root,
    text="Exit",
    command=root.quit,
    bg="#E8F5BD",
    fg="black",
    font=("Arial", 11, "bold"),
    width=20
).pack(pady=20)

root.mainloop()