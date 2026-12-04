# sonar-cloud

A minimal Flask "Hello, World!" app with a GitHub Actions pipeline that runs tests
with coverage and scans the code with [SonarCloud](https://sonarcloud.io).

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 (also `/health` and `/greet/<name>`).

Run the tests:

```powershell
pytest --cov=app --cov-report=term
```

## SonarCloud setup (personal account)

1. Sign in to https://sonarcloud.io with GitHub.
2. **+ > Analyze new project**, import your personal organization (`gokuldeepak`)
   and select the `sonar-cloud` repository.
3. Choose **With GitHub Actions** as the analysis method. SonarCloud shows a
   `SONAR_TOKEN` value.
4. In GitHub: **Settings > Secrets and variables > Actions > New repository secret**,
   name `SONAR_TOKEN`, paste the token.
5. In SonarCloud: **Administration > Analysis Method**, turn **off** Automatic
   Analysis (CI-based analysis and automatic analysis can't run together).
6. Check `sonar.organization` and `sonar.projectKey` in
   `sonar-project.properties` match **Administration > Information** in SonarCloud.
7. Push to `main` (or open a PR). The **Build and SonarCloud Scan** workflow runs
   and results appear on the SonarCloud dashboard.
