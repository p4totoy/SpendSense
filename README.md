# SpendSense | SE2 Week 01
Students need a way to distinguish a temporary spending spike from a recurring expense. Compare four-week averages with ridge regression for next-week spending. The website and model are planned, not included.

## Reproduce
From this folder in Git Bash run `python generate.py` (Python 3.11, standard library only), then `sha256sum -c SHA256SUMS`. Run `git log --oneline` for history. The script overwrites both CSVs. Seed 42; 20 fictional profiles, 52 Monday-based weeks each. Odd profiles trend upward; even profiles have stable base rates. Each week has 13 purchases with random variation and a 10% chance of a PHP 350 school surcharge. Flags use 1 for true. No real accounts. Coursework only pending team release terms and instructor approval. Do not publish private ledgers or credentials.

## Ownership and backlog
Resurreccion: confirm dataset approval, regenerate both files and check hashes; compare forecasts on weeks 41–52 using MAE and RMSE. Leopoldo: implement tracking and test cross-account access denial. Both: review each other's changes. See Week01.docx W1-D for the schedule, acceptance tests and risk register. Proposed dependencies: Flask, SQLite and scikit-learn; none needed for generation.
