# Transaction Fraud Review
Financial Big Data Analytics | A.N.M Feroz Rashid Ovi | DIU, ITM

## Run in Google Colab
1. Open colab.research.google.com. Choose File > Upload notebook and select Fraud_Review.ipynb.
2. Save a copy in Drive. Select Runtime > Run all. The final cell downloads fraud_results.zip. Extract predictions.csv and metrics.json. The supplied outputs are a reference run.
3. Review the chronological split and confusion counts before the presentation. The data generator runs locally inside the notebook. No API key or external data download is needed.
4. For a local run, install requirements with python -m pip install -r requirements.txt, then run python analysis.py from this directory. requirements.txt records the tested versions.

## Power BI Desktop
1. Extract the entire project ZIP. Keep Review.pbip and its two sibling directories together. Open Review.pbip with a current Power BI Desktop supporting enhanced report format. Enable Power BI project / enhanced report format if your Desktop version requests it, and restart.
2. Select Home > Refresh. The model embeds the reference test CSV as a compressed Power Query source. Refresh loads the rows without a local file path. The model and report source were generated programmatically. Desktop rendering and PBIX export require a Windows check.
3. Check the overview with all filters cleared: 11,906 transactions, 146 actual fraud, 592 alerts, 83 missed. Select Missed fraud in the outcome slicer. The detail table should contain 83 rows. Clear the filter before taking the overview screenshot.
4. File > Save As > Power BI Desktop file (.pbix). Name the file Fraud_Review.pbix. Reopen it and check the four totals. Capture the overview and the filtered detail for the report.
5. To use a fresh run, replace the Review query in Transform data > Advanced Editor with the contents of refresh_from_csv.pq, edit its path, and choose Close & Apply. Keep the same column names.
6. If the project format is unsupported, create a blank Desktop report. Import outputs/predictions.csv via Get data > Text/CSV, rename the table Review, then add the five measures in measures.txt individually. Use four cards (Transactions, Actual fraud, Alerts, Missed fraud), a clustered column chart (channel by Alerts and Detected fraud), an outcome slicer and detail table (ID, timestamp, channel, amount, score, actual label, flag, outcome).

## GitHub and submission
Create or open the course repository, upload the extracted source tree preserving the folders, commit, then check the README and notebook render. Include the final PBIX and PDF. The team can also distribute the PBIX through the course submission channel. Replace the dashboard preview in the report with the actual Desktop capture and add the repository URL before submission. Use report_source.py to rebuild: install reportlab, then run python report_source.py from the project root. Place dashboard.png and repository_url.txt beside this README first. Add remaining team names to the report source if applicable.

## Five-minute demo
0:00 Show the question: which transactions fit a limited review queue?
0:30 Show dataset generation and the seven raw fields. Explain synthetic labels.
1:30 Show the chronological split, training and the validation-only threshold.
2:30 Explain 63 detections, 529 false alerts and 83 misses on the untouched test period.
3:30 Open Power BI; click Missed fraud; inspect one row's score against the threshold. Clear the filter.
4:30 Show the architecture in the PDF and the GitHub README. Explain the limits of simulated evidence.
