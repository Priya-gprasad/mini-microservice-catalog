# Mini Microservice Catalog

A beginner-friendly microservices project with three independent Flask REST APIs:
- **Catalog Service** — product catalogue endpoints.
- **Users Service** — user profile and interests endpoints.
- **Recommendations Service** — calls both other services and returns products matching a user's interests.

## Architecture

```text
Client
  |
  +----> Catalog Service (Azure App Service 1)
  |        GET /products
  |
  +----> Users Service (Azure App Service 2)
  |        GET /users/{id}
  |
  +----> Recommendations Service (Azure App Service 3)
           GET /recommendations/{user_id}
              |                 |
              +--> Users API    +--> Catalog API
```

## Run locally (Python 3.11 recommended)

Open three terminals from the project root.

**Terminal 1**
```bash
cd catalog-service
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Catalog runs at `http://127.0.0.1:8000`.

**Terminal 2**
```bash
cd users-service
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Users runs at `http://127.0.0.1:8001`.

**Terminal 3**
```bash
cd recommendations-service
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Recommendations runs at `http://127.0.0.1:8002`.

The recommendation service reads `CATALOG_SERVICE_URL` and `USERS_SERVICE_URL`. Their defaults above work for the local three-terminal setup.

## Test endpoints

- `http://127.0.0.1:8000/health`
- `http://127.0.0.1:8000/products`
- `http://127.0.0.1:8001/health`
- `http://127.0.0.1:8001/users`
- `http://127.0.0.1:8001/users/1`
- `http://127.0.0.1:8002/health`
- `http://127.0.0.1:8002/recommendations/1`

Expected recommendation result for user 1 includes products in the Books and Electronics categories.

## Run automated tests

From each service folder:
```bash
pip install -r requirements.txt
python -m unittest -v
```

## Azure deployment

Create **three separate Linux Azure App Services** using the Python 3.11 runtime:
1. catalog service app
2. users service app
3. recommendations service app

For each App Service, configure the startup command:
```bash
gunicorn --bind=0.0.0.0:8000 app:app
```
Set application settings:
- Catalog App: no service URL settings required.
- Users App: no service URL settings required.
- Recommendations App:
  - `CATALOG_SERVICE_URL` = `https://YOUR-CATALOG-APP.azurewebsites.net`
  - `USERS_SERVICE_URL` = `https://YOUR-USERS-APP.azurewebsites.net`

Replace the example hostnames with your actual Azure App Service URLs. Do not commit credentials or publish profiles to this repository.

## Configure GitHub Actions CI/CD

The workflow at `.github/workflows/deploy.yml` runs all three test suites. After all tests pass on a push to `main`, it deploys the three services separately.

In GitHub repository Settings > Secrets and variables > Actions, add these six repository secrets:
- `AZURE_CATALOG_APP_NAME`
- `AZURE_CATALOG_PUBLISH_PROFILE`
- `AZURE_USERS_APP_NAME`
- `AZURE_USERS_PUBLISH_PROFILE`
- `AZURE_RECOMMENDATIONS_APP_NAME`
- `AZURE_RECOMMENDATIONS_PUBLISH_PROFILE`

Get each publish profile from the corresponding Azure App Service's Overview page using **Get publish profile**. Store the downloaded XML contents as the matching GitHub secret. Keep these secrets private.

After pushing to `main`, open the repository's **Actions** tab and verify that tests and deployments succeed.

## Submission evidence checklist

Capture your own screenshots after running/deploying:
1. Three service health endpoints returning healthy.
2. Catalog `/products` JSON response.
3. Users `/users/1` JSON response.
4. Recommendations `/recommendations/1` response proving it calls both services.
5. GitHub repository file structure.
6. GitHub Actions successful workflow run.
7. Azure portal showing all three App Services running.
8. Each deployed Azure endpoint in a browser.

## Notes

This demonstration uses in-memory sample data to keep the assignment small and easy to understand. It is a learning prototype, not a production system. A production implementation would add persistent databases, authentication, logging, retries, monitoring and secure service-to-service communication.
