# Обновление форка · Actualizarea unui fork

В своей копии проверьте ветку и адреса. Сохраните свои изменения отдельным локальным коммитом или
временно уберите их через `git stash push -u`. Не добавляйте в Git профиль, договоры или секреты.
Следующие команды предполагают чистую рабочую копию и основную ветку `main`.

În copia proprie verificați ramura și adresele. Păstrați modificările într-un commit local separat sau
temporar cu `git stash push -u`. Nu adăugați profiluri, contracte sau secrete în Git.
Comenzile presupun un director curat și ramura principală `main`.

```bash
git status -sb
git remote -v
```

Для форка `origin` указывает на ваш форк. Добавьте `upstream` только при его отсутствии.
Если он уже есть, убедитесь, что адрес совпадает. При несовпадении остановитесь и проверьте репозиторий.

Pentru un fork, `origin` indică propriul fork. Adăugați `upstream` doar dacă lipsește.
Dacă există deja, verificați adresa înainte de a continua.

```bash
git remote add upstream https://github.com/achislaru/legal-engine.git
```

```bash
git switch main
git fetch origin
git merge --ff-only origin/main
git fetch upstream
git log --oneline --left-right HEAD...upstream/main
git merge --ff-only upstream/main
```

Если ветки разошлись, остановитесь на отказавшей команде. Создайте ветку интеграции
`git switch -c integrate-legal-engine` и выполните `git merge upstream/main` (при расхождении с собственным
форком сначала `git merge origin/main`). Проверьте конфликты, сохраните свои правки, завершите слияние
или отмените его через `git merge --abort`. После проверки верните результат в свою ветку обычным
слиянием. Если использовали stash, восстановите изменения через `git stash apply` и проверьте их.

Dacă istoricul diferă, opriți seria la comanda refuzată. Creați o ramură cu
`git switch -c integrate-legal-engine` și rulați `git merge upstream/main` (mai întâi `git merge origin/main`
dacă propriul fork a avansat separat). Rezolvați conflictele păstrând adaptările și încheiați îmbinarea
sau anulați-o cu `git merge --abort`. După verificare integrați rezultatul în ramura proprie prin merge.
Dacă ați folosit stash, recuperați modificările cu `git stash apply` și verificați-le.

```bash
./install.sh
python3 tools/doctor.py
```

Повторите исходные параметры установки, включая `SKILLS_DIR`, если он был задан. Проверьте версию,
`READY` и отсутствие `SKIP`. Установщик обновляет символьные ссылки и оставляет обычные каталоги на месте.
Откройте новую сессию Claude Code. Профиль остаётся отдельно. Для публикации в своём форке после
проверки используйте обычный `git push origin main` из своей обновлённой `main`.

Folosiți aceleași opțiuni de instalare, inclusiv `SKILLS_DIR` dacă a fost setat. Verificați versiunea,
`READY` și eventualele mesaje `SKIP`. Instalarea actualizează legăturile simbolice și păstrează directoarele
obișnuite. Deschideți o sesiune nouă Claude Code. Profilul rămâne separat. Pentru a publica în propriul
fork după verificare, folosiți `git push origin main` din ramura proprie `main` actualizată.
