# FindIt & NeedIt – DevOps Group 7

Community platform: lost & found, community needs, local services, assistance & announcements.

## Team
| Member | Role | App |
|---|---|---|
| Makoue Ngaha Landry (A) | Lead, core, CI/CD, Docker | core |
| <name> (B) | Lost & Found | lostfound |
| <name> (C) | Needs & Services | needs, services |
| <name> (D) | Community | community |

## Run locally
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

## Run with Docker
(keep the section Claude Code already wrote)

## Git workflow
- main = releases, develop = integration
- Branches: feature/<app>-<task>
- PR into develop, 1 approval + green CI required
- Commits: Conventional Commits (feat, fix, test, docs, ci)