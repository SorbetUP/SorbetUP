# Maintaining this profile

No automation, external service or scheduled job: the README is static and stays
correct until the projects it describes change.

## Layout

| Path | Role |
| --- | --- |
| `README.md` | The profile |
| `scripts/build_header.py` | Source of the four header SVGs |
| `assets/header-*.svg` | Generated: wide and narrow, light and dark |
| `assets/graphimo-canvas.png` | Copied from Graphimo's `docs/images` |
| `assets/data-efficiency.png` | Copied from FaceOcclusion's `assets` |
| `assets/fonts/` | IBM Plex, under the SIL Open Font License |

## Changing the header

```bash
conda create -n profile python=3.12
conda activate profile
pip install -r requirements.txt
python scripts/build_header.py
black . && ruff check . && pytest -q
```

## Before every change

- State only what a public repository shows. Say "fork", "team project" or
  "work in progress" where it applies.
- Re-check numbers against the project that produced them.
- Never name private repositories, unpublished research, an employer, a school,
  a place or a contact address.
- Commit with a GitHub `noreply` address.
- Preview in light and dark themes, on a desktop and on a phone.

## When to update

- Graphimo leaves release candidate, or gets a release: update its status line
  and screenshot.
- FaceOcclusion is finished: update its status and findings.
- A research result is public and reproducible: add it above "Questions I care
  about", with a link.
