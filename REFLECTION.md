# Reflection

Name: Suvijuk Samitimata

Answer each question in 2–3 sentences.

**1. Which antipatterns from the lecture did `train_all.py` show? Point to the lines.**

> It is one monolithic script (lines 14–45) that mixes every stage, so no stage can be tested or rerun on its own. It hard-codes the data file (line 15), the date format (line 19) and the tree depth (line 35). It also keeps a dead experimental code path, `USE_LOG_PRICE` (lines 27–31).

**2. Suppose there were no test and no evaluation gate. What would have happened when the 2026 batch arrived? Think about both the crash and the missing `sqft` values.**

> The new date format would have crashed the run, which is easy to notice if someone is watching, although the old model would stay in use until it was fixed. The 12 missing `sqft` values are more dangerous: after fixing only the dates, the decision tree would train on them without any error. With no test or gate, nothing would catch that, and a model would be saved even if its predictions had become much worse.

**3. In the real marketplace, which non-ML parts of the system should trigger this pipeline or feed it data?**

> The sales system should feed the pipeline each new batch of completed sales through its export or a data warehouse, with an agreed format so that changes do not arrive unannounced. The arrival of new data, a scheduler (such as cron or Airflow) and CI on code changes should trigger it.
