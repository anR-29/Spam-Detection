# SMS Spam Analysis and Detection

This project uses Python, SQLite, and Power BI to explore patterns in SMS messages. It also uses scikit-learn to compare two classifiers on the same held-out test set.

**Main finding:** Logistic regression caught 8 more spam messages than Naive Bayes and wrongly flagged 1 more legitimate message.

## Dataset

The [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection) contains 5,574 labeled messages. The label `ham` means legitimate.

| Label | Messages | Average length |
|---|---:|---:|
| Legitimate (`ham`) | 4,827 | 71.5 characters |
| Spam | 747 | 138.7 characters |

Spam accounted for 13.4% of the original messages. The analysis uses all 5,574 rows. For modeling, exact duplicate texts were removed before splitting the data, leaving 5,171 unique messages.

## Run the analysis

Open PowerShell in the project folder. The `SMSSpamCollection` data file is included in this repository.

```powershell
python .\02_count_labels.py
python .\03_load_messages.py
python .\04_export_summary.py
```

The loader creates `spam_project.sqlite`. The export script queries SQLite and writes `message_summary.csv` for Power BI.

## Train and test the models

1. Open [spam_detection.ipynb](spam_detection.ipynb) in Google Colab.
2. Upload `spam_project.sqlite` using the Colab **Files** sidebar.
3. Run the notebook. At the end, type a sample message to get a prediction from each model.

Both pipelines use TF-IDF to convert message text into numerical features. They fit on the same 4,136 training messages and evaluate on the same 1,035 test messages. The split uses a fixed random seed and keeps the spam proportion similar across both sets.

## Test results

| Metric | Logistic regression | Multinomial Naive Bayes |
|---|---:|---:|
| Accuracy | 96.4% | 95.7% |
| Spam precision | 99.0% | 100.0% |
| Spam recall | 72.5% | 66.4% |
| Spam messages caught | 95 | 87 |
| Spam messages missed | 36 | 44 |
| Legitimate messages wrongly flagged | 1 | 0 |

Always predicting `ham` would give 87.3% accuracy and 0% spam recall on this test set. Naive Bayes had no false spam flags in this test, and it missed 44 of the 131 spam messages.

## Power BI report

Open [Spam Analysis.pbix](Spam%20Analysis.pbix) in Power BI Desktop. The report compares average message length by label and shows the mistakes made by each classifier.

If Power BI asks you to update the source paths, point it to your local copies of [message_summary.csv](message_summary.csv) and [model_comparison.csv](model_comparison.csv).

## Scope

The reported results are based on labeled SMS messages. Evaluating the models on WhatsApp would require a separate labeled WhatsApp test set.
