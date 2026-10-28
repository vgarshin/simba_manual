# AI agent / ИИ-ассистент

Profiles **Data Science environment with AI agent** and **Spark environment** include **OpenCode** (terminal assistant) and **Jupyter AI**. The hub gives every user a personal key for the university LiteLLM gateway at server start, so no personal API keys are needed.

Hands-on guide: `notebooks/50-ai/01_opencode_quickstart.ipynb`.

| Topic | Fact |
|:---|:---|
| Start | Open a terminal, `cd` to your project, run `opencode` |
| Default model | DeepSeek V4 Pro (switch with `/models`) |
| Budget | Weekly, in RUB: 500 standard, more for some groups. Renews Monday 00:00 UTC (03:00 Moscow) |
| Check budget | `python3 ~/.config/opencode/budget` |
| Budget used up | The agent stops answering until renewal; this is not a bug |
| Rules | The agent follows `AGENTS.md`: brief answers, asks before deleting/overwriting, no `sudo` |
| Privacy | Prompts and file contents it reads go to the gateway: do not put passwords, keys or personal data into the agent's context |
| Admins | Models, budgets and groups are managed on the hub admin page `/hub/budgets` |

Нейросеть может ошибаться: проверяйте код и факты, соблюдайте правила вашего курса по использованию ИИ.
