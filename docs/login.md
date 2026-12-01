# Login and first start / Вход и первый запуск

:boom: **Важно / Note:** вход выполняется через учётную запись домена GSOM, например `someone@gsom.spbu.ru`. You need a GSOM account (email address) to log in.

**Шаг 1 / Step 1.** Откройте https://simba-gsom.pu.ru / Open https://simba-gsom.pu.ru

![Login page](../images/shots/hub_login.png)

**Шаг 2 / Step 2.** Нажмите «Sign in with Keycloak SPBU» и введите корпоративную почту и пароль на странице СПбГУ. На вопрос «Оставаться в системе?» нажмите «Да».
Press "Sign in with Keycloak SPBU" and enter your corporate email and password on the SPbU page. If asked to stay signed in, press "Yes".

Кнопка «Sign in with Yandex.Passport» работает, только если ваш Яндекс-логин заранее привязан к учётной записи GSOM (через support@gsom.spbu.ru).
"Sign in with Yandex.Passport" works only if support has linked your Yandex login to your GSOM account first.

**Шаг 3 / Step 3.** Выберите окружение (profile) и нажмите `Start`. Список профилей и их назначение: [profiles.md](profiles.md). Не уверены — оставьте **Data Science environment with AI agent**: это профиль по умолчанию, ИИ-ассистент уже включён.
Choose a profile and press `Start`. See [profiles.md](profiles.md); if unsure, keep the default **Data Science environment with AI agent** (the AI agent is already included).

![Select](../images/shots/hub_spawn.png)

Дождитесь запуска сервера / wait for the progress bar.

:boom: Если сервер не запустился с первого раза (например, `timed out after 600 seconds`), перейдите на `Home` и нажмите `Start My Server` ещё раз — повторный запуск обычно занимает от нескольких секунд до пары минут. If the start fails (e.g. `timed out after 600 seconds`), go to `Home` and press `Start My Server` again — a retry usually takes seconds to ~2 minutes.

![Home](../images/shots/hub_home.png)

**Шаг 4 / Step 4.** Откроется стартовая страница JupyterLab. Начните с `__MANUAL/notebooks/00_START_HERE.ipynb`.
The JupyterLab start page opens. Begin with `__MANUAL/notebooks/00_START_HERE.ipynb`.

![Start page](../images/shots/lab_launcher.png)

Остановить сервер или сменить профиль: `File -> Hub Control Panel -> Stop My Server`. To stop the server or switch profile: `File -> Hub Control Panel -> Stop My Server`.
