# ITE310 Midterm Submission Guide & Copy-Paste Form Answers

All project artifacts are generated, verified, and ready in your workspace:
- **Executed Notebook:** `cic_malmem_2022_midterm.ipynb`
- **Serialized Model Pipeline:** `model.pkl` (11.82 MB)
- **Presentation Slides (<10 MB):** `ITE310_Midterm_Presentation.pptx` (~515 KB)
- **Bonus Streamlit App Bundle:** `bonus_app.zip` (`app.py` + `requirements.txt`) — plus `model_metadata.json` for local demo

---

## Part 1: Copy-Paste Answers for the Submission Form

### 1. Project Title / Domain*
```text
CIC-MalMem-2022: Obfuscated Malware Memory Forensics Multi-Class Classification (Cybersecurity / Malware Analysis)
```

### 2. Dataset Source URL*
```text
https://www.kaggle.com/datasets/luccagodoy/obfuscated-malware-memory-2022-cic/data
```
*(Official UNB reference: https://www.unb.ca/cic/datasets/malmem-2022.html)*

### 3. Dataset Specifications Confirmation*
Check **all three** boxes:
- [x] **Task is Binary or Multi-class Classification or Regression** *(4-Class Classification: `Benign`, `Ransomware`, `Spyware`, `Trojan`)*
- [x] **Dataset contains > 25 input features** *(55 numeric Volatility memory-forensics features, exceeding both the >25 form threshold and >50 guide threshold)*
- [x] **Dataset includes missing values handled** *(Raw CSV audited with 0 native NaNs; `SimpleImputer(strategy="median")` embedded inside `ColumnTransformer` + `Pipeline` to prevent leakage, and stress-tested on unseen `X_test` with 5% injected random `NaN`s = 31,773 missing cells, achieving 85.71% accuracy without errors)*

### 4. Executive Summary: Why Your Chosen Model & Hyperparameters Are Best*
*(Copy and paste directly)*
```text
We formulated a 4-class malware family classification task (Benign, Ransomware, Spyware, Trojan) using 55 numeric Volatility memory-forensics features from 58,062 deduplicated snapshots in CIC-MalMem-2022 (dropping Category and Class to prevent target leakage). All preprocessing—SimpleImputer(strategy="median"), VarianceThreshold(0.0) to drop 3 zero-variance columns, and StandardScaler()—was placed inside a scikit-learn ColumnTransformer and Pipeline fit strictly on training folds. Across 3-fold stratified cross-validation, LogisticRegression underfit severely (0.7466 Val Acc, 0.6165 Macro F1) because linear hyperplanes cannot separate overlapping malware sub-families, while default RandomForest overfit heavily (0.9999 Train Acc vs. 0.8661 Val Acc, 0.1338 generalization gap). Tuned XGBoost won with 88.22% Test Accuracy and 0.8214 Test Macro F1 (1.0000 F1 on Benign).

Why Tuned XGBoost fits this dataset: Gradient boosted trees naturally model non-linear, multi-plugin interactions (e.g., svcscan service counts combined with ldrmodules unlinked DLLs and malfind injections) across skewed, zero-inflated counters and 50%/16.5% class proportions, while L1/L2 leaf regularization controls collinearity across Volatility features.

Why RandomizedSearchCV hyperparameters prevent underfitting/overfitting vs. defaults:
- max_depth=10 (vs. default 6) allows deeper multi-plugin splits needed to distinguish Ransomware, Spyware, and Trojan where depth-6 underfits.
- learning_rate=0.05 with n_estimators=300 (vs. 0.3 and 100) uses 6x smaller step sizes over 3x more boosting rounds to refine sub-family boundaries without overshooting.
- subsample=0.9 and colsample_bytree=0.7 (vs. 1.0) decorrelate trees across the 52 active features to reduce variance.
- reg_alpha=0.1 and reg_lambda=2.0 (vs. 0.0 and 1.0) regularize depth-10 leaf weights, lifting Test Macro F1 from default XGBoost (0.8040) to 0.8214 while avoiding Random Forest's overfitting.
```

### 5. YouTube Presentation Video Link (Unlisted, Max 10 Minutes)*
- Record your screen + camera (max 10 minutes) using the script in Part 2 below.
- Upload to YouTube and set Visibility to **Unlisted** (NOT Private).
- Paste your `https://youtu.be/...` link here.

### 6. Video Checklist Confirmation*
Verify all three before submitting:
- [x] **Duration is 10 minutes or less**
- [x] **Camera is ON with my face visible throughout**
- [x] **Video visibility is set to Unlisted**

### 7. Executed Notebook Link (Google Colab, Kaggle, or GitHub .ipynb)
Upload `cic_malmem_2022_midterm.ipynb` (already executed with all outputs and plots embedded) to **GitHub**, **Google Colab** (via Google Drive share link "Anyone with the link can view"), or **Kaggle**, and paste the shareable URL.

### 8. Upload Your Slide or Midterm Document*
Upload **`ITE310_Midterm_Presentation.pptx`** (~515 KB, under the 10 MB limit).

### 9. Bonus App Source Code
Upload **`bonus_app.zip`** (contains `app.py` + `requirements.txt`) to Google Drive / GitHub and paste the link, **or** deploy on Streamlit Community Cloud with `app.py`, `requirements.txt`, `model.pkl`, and `model_metadata.json` for a Live Demo URL.

### 10. Final Reflection & Future Outlook
*(Copy and paste directly)*
```text
Through this end-to-end midterm project, I learned how critical leakage-free preprocessing and train-vs-validation diagnostics are in real-world security datasets. Removing exact duplicate memory snapshots and dropping identifier/binary label columns (Category, Class) prevented inflated metrics, while inspecting the train-validation gap clearly exposed why Logistic Regression underfit (0.6165 Macro F1) and unpruned Random Forest memorized noise (13.38% accuracy gap). Embedding SimpleImputer(strategy="median") inside a pickled Pipeline also proved that production models can handle corrupted or missing Volatility sensor values gracefully without breaking inference.

For real-world deployment and future iterations, I plan to pursue: (1) a two-stage hierarchical architecture—Stage 1 separating Benign vs. Malware at ~100% accuracy and Stage 2 specializing exclusively on overlapping Ransomware, Spyware, and Trojan behaviors; (2) SHAP-based feature pruning across the 55 dimensions to lower inference latency; (3) probability calibration with analyst-escalation thresholds inside a containerized FastAPI/Streamlit SOC triage service; and (4) automated data-drift monitoring as Windows OS updates alter baseline process and service distributions.
```

---

## Part 2: Easy 10-Minute Video Recording Checklist & Script

### Before You Hit Record (2-Minute Setup)
1. Open **`ITE310_Midterm_Presentation.pptx`** in slideshow/presentation view.
2. Open **`cic_malmem_2022_midterm.ipynb`** in VS Code / Jupyter / browser so you can briefly show the executed cells and `pickle.load()` test.
3. Optional Bonus Demo: Run the Streamlit app in PowerShell from your project folder:
   ```powershell
   .\.venv\Scripts\streamlit.exe run app.py
   ```
   Open `http://localhost:8501` in your browser tab so it is ready for minute 4:30.
4. Turn **Camera ON** (keep your face visible in a corner overlay throughout the entire recording) and start a timer so you finish under **9:30**!

---

### Spoken Script (Target: ~8.5 to 9.5 Minutes)

#### **[0:00 – 1:30] Slides 1–3: Dataset Overview, Problem & EDA**
- *(Slide 1)* "Hello everyone, today I'm presenting my ITE310 Midterm Project on **CIC-MalMem-2022**, classifying obfuscated malware from Windows memory dumps."
- *(Slide 2)* "The dataset comes from the Canadian Institute for Cybersecurity on Kaggle. After removing 534 exact duplicate rows to prevent train/test leakage, we have **58,062 memory snapshots** and **55 numeric Volatility features**—well above the 50-feature requirement. Instead of an easy binary split, I extracted the **4 malware families** from `Category`: **Benign** (50.3%), **Spyware** (16.9%), **Ransomware** (16.4%), and **Trojan** (16.3%), and immediately dropped `Category` and `Class` to prevent target leakage."
- "Even though the raw CSV has 0 missing values, real Volatility RAM dumps often lose fields, so I embedded `SimpleImputer(strategy='median')`, `VarianceThreshold` (which removes 3 constant-zero columns), and `StandardScaler` inside a `ColumnTransformer` and `Pipeline` fit only on training folds."
- *(Slide 3)* "In EDA, these boxplots show why the problem is interesting: `Benign` separates clearly on service counts (`svcscan.nservices`) and average DLLs per process, while `Ransomware`, `Spyware`, and `Trojan` overlap heavily on single features—meaning we need non-linear models."

#### **[1:30 – 4:30] Slides 4–6: Model Comparison, Tuning & "The Why"**
- *(Slide 4)* "I split the data 80/20 stratified and compared 4 distinct classifiers using 3-fold stratified CV. **Logistic Regression** underfit at **0.6165 Macro F1** because linear boundaries cannot separate overlapping malware families. **Default Random Forest** memorized training noise with **99.99% train accuracy** vs. **86.61% validation accuracy**—a **13.4% overfitting gap**. **XGBoost** achieved the highest baseline Macro F1 (**0.8017**) with a much smaller gap (**0.0643**)."
- *(Slide 5)* "I tuned the full XGBoost pipeline with `RandomizedSearchCV` (15 candidates, 3 folds = 45 fits optimizing Macro F1). Why does tuned XGBoost fit this dataset? First, boosted trees capture multi-plugin interactions across `svcscan`, `ldrmodules`, and `malfind`. Second, our tuned parameters directly control bias and variance compared to defaults:
  - `max_depth=10` (vs. default `6`) lets trees learn deeper rules separating malware sub-families;
  - `learning_rate=0.05` with `n_estimators=300` (vs. `0.3` and `100`) takes smaller, safer steps;
  - `subsample=0.9` and `colsample_bytree=0.7` decorrelate trees across the 52 active features;
  - `reg_alpha=0.1` and `reg_lambda=2.0` penalize large leaf weights so depth-10 trees do not overfit."
- *(Slide 6)* "On the 11,613 unseen test samples, tuning improved Test Accuracy from **87.07% to 88.22%** and Test Macro F1 from **0.8040 to 0.8214**, with **100% Benign precision and recall**."

#### **[4:30 – 6:30] Slide 7 + Live Walkthrough: Pickle & Bonus Streamlit App**
- *(Switch briefly to `cic_malmem_2022_midterm.ipynb` Section 7)* "Here in my notebook, I saved `best_model` to `model.pkl` using `pickle.dump()`, reloaded it with `pickle.load()`, and verified exact prediction parity across all 11,613 test rows. Then I injected **5% random `NaN`s (31,773 missing cells)** into `X_test`—and the reloaded pipeline imputed everything cleanly, scoring **85.71% accuracy** without crashing."
- *(Switch to browser `http://localhost:8501`)* "For the bonus deployment, here is my Streamlit app (`app.py`). I can load an unseen test preset like `Benign`, `Spyware`, or `Trojan`, inspect the class probabilities, and toggle **'Simulate missing sensor values'** to watch `SimpleImputer` inside `model.pkl` handle `NaN`s live."

#### **[6:30 – 8:30] Slide 8: Limitations & Future Enhancements**
- *(Slide 8)* "The main limitation shown in our confusion matrix is behavioral overlap between **Ransomware** and **Trojan** (~0.74 F1 each), because both inject memory and hide handles in similar ways."
- "Next steps I would pursue: (1) SHAP or PCA feature pruning from 55 down to ~25 features; (2) a two-stage hierarchical classifier—Stage 1 filtering Benign vs. Malware at ~100%, Stage 2 dedicated only to distinguishing Ransomware, Spyware, and Trojan; and (3) stacking XGBoost, LightGBM, and CatBoost with probability calibration for SOC triage."

#### **[8:30 – 10:00] Slide 9: Key Takeaways & Wrap-Up**
- *(Slide 9)* "To wrap up: leakage-free pipelines prevented inflated accuracy, train-vs-validation diagnostics exposed underfitting in Logistic Regression and overfitting in Random Forest, and tuned XGBoost serialized to `model.pkl` gave us a robust, missing-value-safe malware classifier. Thank you for watching!"
