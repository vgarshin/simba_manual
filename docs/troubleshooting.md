# Troubleshooting / Проблемы и решения

| Symptom | Cause | What to do |
|:---|:---|:---|
| `Timeout. Server did not start at 600 seconds` | High load: a new node is being added to the cluster | Go to `Home` and press `Start My Server`, or wait 5-10 minutes and retry. If the profile is rarely used its image must be downloaded first. |
| Server will not start, hub says disk limit reached | Home folder is at or above the quota (20/40 GB) | See [storage-and-quotas.md](storage-and-quotas.md), free space, start again |
| Server stops or the kernel dies while working | Out of memory (profile limit) | Process data in chunks, close other notebooks; users with heavy tasks can ask for an advanced profile |
| `Budget has been exceeded` in the AI agent | Weekly AI budget is spent | Wait for Monday 00:00 UTC; see [ai-agent.md](ai-agent.md) |
| Notebook prints `CHECK FAILED` | Notebook needs another profile | Stop the server (`File -> Hub Control Panel`) and start the profile named in the message |
| My changes in `__MANUAL` disappeared | The folder is overwritten at every start | Work in a copy in your home folder |
| `pip install` is gone after restart | Only your home folder persists | Install with `pip install --user <pkg>` or re-run the install cell; for permanent needs ask support to add a package to the image |
| Cannot connect to PostgreSQL | Wrong profile or host | Use **Databases environment #1**, host `miba-postgres-demo`, credentials from env variables `POSTGRESQL_USER`, `POSTGRESQL_PASSWORD` |
| Login fails | Account problem | Use your `@gsom.spbu.ru` account; if the password is rejected, contact GSOM IT |

Support: ask your course instructor or write to support@gsom.spbu.ru from your GSOM address, with your login and a short description (this is the address used in the hub Help page).
