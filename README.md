
# SMS Spam Analysis and Detection

This project explores differences between legitimate and spam SMS messages and
compares two classifiers on messages held out from training. Python loads the
data, SQLite summarizes it, scikit-learn trains the classifiers in Google
Colab, and Power BI presents the findings.

## Dataset

The [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)
contains 5,574 labeled messages. The label `ham` means legitimate. The raw
analysis uses all 5,574 rows. For modeling, exact duplicates are collapsed to
one copy per text. The duplicate-label check found no conflicting labels,
leaving 5,171 distinct message texts.

## Reproduce the analysis

Download and extract `SMSSpamCollection` into this project folder. Open
PowerShell in the same folder and run:

```powershell
python .\02_count_labels.py
python .\03_load_messages.py
python .\04_export_summary.py
```

The loader builds `spam_project.sqlite`. The export script runs a SQLite
summary query and writes `message_summary.csv`. The CSV should show 747 spam
messages averaging 138.7 characters and 4,827 legitimate messages averaging
71.5 characters. Spam accounts for 13.4% of the original rows.

## Train and test the models

Open [Untitled0.ipynb](Untitled0.ipynb) in Google Colab. Upload
`spam_project.sqlite` using the Files sidebar and run the notebook. It uses one
stratified 80/20 split with a fixed seed of 42, giving both models the same
4,136 training messages and 1,035 test messages. Each model fits its TF-IDF
vectorizer and classifier on the training set. At the end, type a message to
see both predictions.

## Test results

| Metric | Logistic regression | Multinomial Naive Bayes |
| --- | ---: | ---: |
| Accuracy | 96.4% | 95.7% |
| Spam precision | 99.0% | 100.0% |
| Spam recall | 72.5% | 66.4% |
| Spam caught | 95 | 87 |
| Spam missed | 36 | 44 |
| Legitimate messages wrongly flagged | 1 | 0 |

An always-legitimate prediction would score 87.3% accuracy and 0% spam recall
on this test set. Logistic regression caught eight more spam messages than
Naive Bayes and wrongly flagged one more legitimate message. Naive Bayes's
100% precision describes the 87 messages it flagged on this test set.

## Power BI report

Open [Spam Analysis.pbix](Spam%20Analysis.pbix) in Power BI Desktop.
If Power BI asks for the CSV paths, point the message summary source to
`message_summary.csv`. To recreate the comparison source, save the following
as `model_comparison.csv` in the project folder and select it as the source
for the model comparison.

```csv
model,outcome,message_count
Logistic regression,Spam missed,36
Logistic regression,Legitimate messages wrongly flagged,1
Naive Bayes,Spam missed,44
Naive Bayes,Legitimate messages wrongly flagged,0
```

The comparison matrix uses outcome as rows, model as columns, and the sum
of message count as values. Its grand totals are disabled in the intended
layout because both models evaluated the same test messages.

## Scope

The evaluation measures performance on this labeled SMS dataset. Measuring
WhatsApp performance would require a separate labeled WhatsApp test set.
