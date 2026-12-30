# Folders, storage and quotas / Папки и хранилище

## Folders in your home
| Folder | What | Notes / Важно |
|:---|:---|:---|
| `__MANUAL` | This manual and demo notebooks | Read-only, refreshed from the repository once a day. Copy a notebook to your home folder before editing. Папка только для чтения, обновляется раз в день. |
| `__SHARED` | Open exchange between all hub users | Everyone can read, write and delete. Treat as public, never put private data there. Доступно всем на запись и удаление. |
| `__DATA` | Course materials | Read-only for students. Только чтение. |
| `__<PROJECT>` (e.g. `__ANIMALS`) | Project folder of your team | Appears only if you are a member of the project; read/write for members. Появляется только у участников проекта. |
| everything else in home | Your own files | Stored persistently; counts towards your quota. |

## Disk quota
- Capacity depends on the instance and your home volume. Open **Hub → Home** to see its size and sampled usage in GiB. In a running server, use `df -h /home/jovyan` to see current free space. Shared and project folders have separate storage. A full home volume can prevent your server from starting.
- Объём зависит от инстанса и вашего домашнего диска. В разделе **Hub → Home** показаны объём диска и последнее измерение в ГиБ. На запущенном сервере проверьте свободное место командой `df -h /home/jovyan`. Общие папки и папки проектов хранятся отдельно. Переполненный домашний диск может помешать запуску сервера.
- Typical space eaters: datasets, model caches (`~/.cache/huggingface`, `~/.cache/torch`), `~/.local`, checkpoints, `mlflow` runs, unneeded virtual environments.

Find large things / найти, что занимает место (in a terminal):
```bash
du -xh --max-depth=1 "$HOME" | sort -h | tail -15
du -xh --max-depth=1 "$HOME/.cache" | sort -h | tail
```
Delete with `rm -r <folder>` after checking what it is. Deleted files cannot be restored.

## Exchanging files
- Between your own computer and the server: drag-and-drop in the JupyterLab file browser (upload), or right-click -> Download.
- Between users: `__SHARED` for open exchange, project folders for a team.
