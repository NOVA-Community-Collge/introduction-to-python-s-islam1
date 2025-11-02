[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/PdfFfqjA)
[![Open in Codespaces](https://classroom.github.com/assets/launch-codespace-2972f46106e565e64193e422d61a12cf1da4916b45550586e14ef0a7c637dd04.svg)](https://classroom.github.com/open-in-codespaces?assignment_repo_id=21422451)
# ITD195 – Week 1: Lists & Dictionaries (Cyber Log Analyzer)

Welcome to your first coding assignment! You will build small utility functions to analyze
simple authentication logs using **lists** and **dictionaries**.

> **Learning goals**
> - Create and iterate through Python lists and dictionaries
> - Use dictionary counters and sorting
> - Write clean, testable functions

## 🚀 What you’ll build
Implement the functions in `starter/main.py`:
1. `count_failed_logins(logs)` → returns how many log entries have `status == "FAIL"`
2. `top_n_ips(logs, n)` → returns the top _n_ source IPs by frequency (list of tuples: `(ip, count)`)
3. `merge_user_permissions(perms_list)` → merges a list of user-permission dicts into one dict of `{user: set(permissions)}`

A **log entry** is a dictionary like:
```python
{
  "user": "alice",
  "src_ip": "192.168.1.10",
  "status": "FAIL"  # or "OK"
}
```

## 🧪 How your work is graded
- We use **pytest** autograding.
- Do **not** change function names or signatures.
- You may add helper functions if you wish.

### Run tests locally
```bash
pip install -r requirements.txt
pytest -q
```

### Codespaces (one‑click)
This repo includes a `.devcontainer` for GitHub Codespaces. Launch Codespaces → tests run with:
```bash
pytest -q
```

## ✅ Acceptance criteria (rubric)
- `count_failed_logins` returns correct count for mixed logs.
- `top_n_ips` returns a **list of (ip, count)** sorted by count desc, then ip asc for ties.
- `merge_user_permissions` returns a dict where values are **sorted lists** (deterministic order) derived from a **set** union.

## 🧑‍💻 Starter files
```
starter/
  main.py            # Implement your functions here
tests/
  test_main.py       # Autograder tests
.github/workflows/
  test.yml           # CI: runs pytest on push
.devcontainer/
  devcontainer.json  # Codespaces environment
requirements.txt
```

## 📝 Academic integrity
Work individually unless your instructor says otherwise. Cite any external sources in `README.md` under a **References** section.

## 📅 Due date
See Canvas for the actual due date.

---

### 📦 Using this in GitHub Classroom (Instructor)
1. Create a new repo from this template and mark it as **Template repository**.
2. In GitHub Classroom assignment → **Add your starter code** → choose this repo.
3. Visibility: **Private**; do **not** grant students admin.
4. Add **GitHub Codespaces** as the online IDE (optional but recommended).
5. Autograding will run via GitHub Actions in each student repo.
