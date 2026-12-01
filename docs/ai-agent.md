# AI agent / ИИ-ассистент

The AI agent is included in the default profile **Data Science environment with AI agent** and in **Spark environment with AI agent**: **OpenCode** (terminal assistant) and **Jupyter AI** (chat in JupyterLab). The hub gives every user a personal key for the university LiteLLM gateway at server start, so no personal API keys are needed.

Hands-on guide: `notebooks/50-ai/01_opencode_quickstart.ipynb`.

| Topic | Fact |
|:---|:---|
| Start | Open a terminal, `cd` to your project, run `opencode` |
| Models | Default: **DeepSeek V4.1 Flash (Cloud.ru)**. Switch with `/models`: GLM-5.3-Flash, Qwen3.6 35B, Alice AI LLM Flash |
| Free model | **GLM-5.3-Flash Free** runs on OpenCode's external free tier: it spends no budget, but is subject to the free service's availability and rate limits |
| Budget | Weekly (7 days), in RUB: 500 standard, more for some groups |
| Check budget | `python3 ~/.config/opencode/budget` in a terminal or `/budget` inside OpenCode: shows the limit, spend, remaining and the exact renewal time |
| Budget used up | LiteLLM models answer "Budget has been exceeded" until renewal; the free model keeps working. This is not a bug |
| Rules | The agent follows `AGENTS.md`: brief answers, asks before deleting/overwriting, no `sudo` |
| Privacy | Prompts and file contents it reads go to the gateway: do not put passwords, keys or personal data into the agent's context |
| Admins | Models, budgets and groups are managed on the hub admin page `/hub/budgets` |

Нейросеть может ошибаться: проверяйте код и факты, соблюдайте правила вашего курса по использованию ИИ.
