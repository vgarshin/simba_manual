# Troubleshooting / Проблемы и решения

| Symptom | Cause | What to do |
|:---|:---|:---|
| `Spawn failed: timed out after 600 seconds` | High load: a new node is being added to the cluster, the first start there is slow | Go to `Home` and press `Start My Server` again: a retry lands on an already prepared node and usually starts in seconds to ~2 minutes. If it repeats, wait 5-10 minutes. |
| `Spawn failed: Server at ... didn't respond in 60 seconds` | The server booted too slowly on a busy node | Start the server again from `Home`. |
| Hub reports a full home disk / Hub сообщает, что домашний диск заполнен | The home volume is full / На домашнем диске закончилось место | See [storage and quotas](storage-and-quotas.md). If you cannot start a server to free space, contact support. / Если не удаётся запустить сервер и освободить место, обратитесь в поддержку. |
| Server stops or the kernel dies while working | Out of memory (profile limit) | Process data in chunks, close other notebooks; users with heavy tasks can ask support for an advanced profile |
| `Budget has been exceeded` in the AI agent | Weekly AI budget is spent | Check the exact renewal time with `python3 ~/.config/opencode/budget`; see [ai-agent.md](ai-agent.md) |
| AI agent does not answer at all | Possible temporary gateway outage | Run the budget command above: if it fails too, wait and retry later, or use the free GLM model; if it lasts, write to support |
| Notebook prints `CHECK FAILED` | Notebook needs another profile | Stop the server (`File -> Hub Control Panel`) and start the profile named in the message |
| Cannot save into `__MANUAL` | The folder is a read-only mount | Work in a copy in your home folder |
| `pip install` is gone after restart | Only your home folder persists | Install with `pip install --user <pkg>` or re-run the install cell; for permanent needs ask support to add a package to the image |
| Cannot connect to PostgreSQL | Wrong profile or host | Use **Databases environment #1**, host `miba-postgres-demo`, credentials from env variables `POSTGRESQL_USER`, `POSTGRESQL_PASSWORD` |
| Login fails | Account problem | Use "Sign in with Keycloak SPBU" with your `@gsom.spbu.ru` account; if the password is rejected, contact GSOM IT |

Support: ask your course instructor or write to support@gsom.spbu.ru from your GSOM address, with your login and a short description (this is the address used in the hub Help page).
