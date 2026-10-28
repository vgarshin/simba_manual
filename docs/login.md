# Login and first start / Вход и первый запуск

> Screenshots in `images/manual_*.png` come from the previous platform version and the spawn page has been redesigned since; the steps are the same. They will be refreshed.
> Скриншоты сделаны на прежней версии платформы, интерфейс с тех пор обновлён; порядок действий тот же.

:boom: **Важно / Note:** вход выполняется через учётную запись домена GSOM, например `someone@gsom.spbu.ru`. You need a GSOM account (email address) to log in.

**Шаг 1 / Step 1.** Откройте https://simba-gsom.pu.ru / Open https://simba-gsom.pu.ru

![Login page](../images/shots/hub_login.png)

**Шаг 2 / Step 2.** Нажмите «Sign in with GSOM account»: логин — адрес эл. почты, затем пароль. На вопрос «Оставаться в системе?» нажмите «Да».
Press "Sign in with GSOM account": email as login, then password. If asked to stay signed in, press "Yes".

![Login](../images/manual_1.png) ![Password](../images/manual_2.png) ![Stay](../images/manual_3.png)

**Шаг 3 / Step 3.** Выберите окружение (profile) и нажмите `Start`. Список профилей и их назначение: [profiles.md](profiles.md). Не уверены — выбирайте **Data Science environment with AI agent**.
Choose a profile and press `Start`. See [profiles.md](profiles.md); if unsure, take **Data Science environment with AI agent**.

![Select](../images/manual_4_1.png)

Дождитесь запуска сервера / wait for the progress bar:

![Progress](../images/manual_5.png)

:boom: Если сервер не запустился с первого раза, перейдите на `Home` и нажмите `Start My Server` ещё раз. If the start fails, go to `Home` and press `Start My Server` again.

![Home](../images/manual_6.png) ![Start](../images/manual_7.png)

**Шаг 4 / Step 4.** Откроется стартовая страница JupyterLab. Начните с `__MANUAL/notebooks/00_START_HERE.ipynb`.
The JupyterLab start page opens. Begin with `__MANUAL/notebooks/00_START_HERE.ipynb`.

![Start page](../images/manual_8_1.png)

Остановить сервер или сменить профиль: `File -> Hub Control Panel -> Stop My Server`. To stop the server or switch profile: `File -> Hub Control Panel -> Stop My Server`.
