#!/usr/bin/env python3
"""Apply the Russian UI language option to PS MTP Explorer Plus."""
from pathlib import Path
import json
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def replace_once(relative_path, old, new):
    path = ROOT / relative_path
    source = path.read_text(encoding="utf-8")
    count = source.count(old)
    if count != 1:
        raise SystemExit(
            f"{relative_path}: expected one matching source block, found {count}. "
            "The repository revision may have changed; stop without guessing."
        )
    path.write_text(source.replace(old, new, 1), encoding="utf-8")


# Keep the translation count available even when the migration was
# already applied by a previous workflow run.
pairs = []

# Avoid duplicating the migration when the workflow is run again.
if "PSMTP_LANGUAGE_RUSSIAN" not in (
    ROOT / "src/ps4/preferences.h"
).read_text(encoding="utf-8"):

    replace_once(
        "src/ps4/preferences.h",
        "typedef struct {int list_view,sort_mode,speed_boost,install_mode,theme;} psmtp_preferences;",
        "enum {PSMTP_LANGUAGE_ENGLISH=0,PSMTP_LANGUAGE_RUSSIAN,PSMTP_LANGUAGE_COUNT};\n"
        "typedef struct {int list_view,sort_mode,speed_boost,install_mode,theme,language;} psmtp_preferences;"
    )

    replace_once(
        "src/ps4/preferences.c",
        "p->theme>=PSMTP_THEME_LIGHT && p->theme<PSMTP_THEME_COUNT;",
        "p->theme>=PSMTP_THEME_LIGHT && p->theme<PSMTP_THEME_COUNT &&\n"
        "        p->language>=PSMTP_LANGUAGE_ENGLISH && p->language<PSMTP_LANGUAGE_COUNT;"
    )

    replace_once(
        "src/ps4/preferences.c",
        "unsigned version,list,sort,boost,mode=0,legacy_direct,theme=PSMTP_THEME_LIGHT;const char *cursor=text;psmtp_preferences next;",
        "unsigned version,list,sort,boost,mode=0,legacy_direct,theme=PSMTP_THEME_LIGHT,language=PSMTP_LANGUAGE_ENGLISH;const char *cursor=text;psmtp_preferences next;"
    )

    replace_once(
        "src/ps4/preferences.c",
        'field(&cursor,"version=",6,&version)',
        'field(&cursor,"version=",7,&version)'
    )

    replace_once(
        "src/ps4/preferences.c",
        'if(version==4){\n'
        '        if(field(&cursor,"theme=",1,&theme))return MTP_PROTOCOL;\n'
        '        if(theme==1)theme=PSMTP_THEME_CLASSIC;\n'
        '    }else if(version>=5 && field(&cursor,"theme=",PSMTP_THEME_COUNT-1,&theme))return MTP_PROTOCOL;\n'
        '    if(*cursor)return MTP_PROTOCOL;\n'
        '    next.list_view=(int)list;next.sort_mode=(int)sort;next.speed_boost=(int)boost;next.install_mode=(int)mode;next.theme=(int)theme;*p=next;return 0;',
        'if(version==4){\n'
        '        if(field(&cursor,"theme=",1,&theme))return MTP_PROTOCOL;\n'
        '        if(theme==1)theme=PSMTP_THEME_CLASSIC;\n'
        '    }else if(version>=5 && field(&cursor,"theme=",PSMTP_THEME_COUNT-1,&theme))return MTP_PROTOCOL;\n'
        '    if(version>=7 && field(&cursor,"language=",PSMTP_LANGUAGE_COUNT-1,&language))return MTP_PROTOCOL;\n'
        '    if(*cursor)return MTP_PROTOCOL;\n'
        '    next.list_view=(int)list;next.sort_mode=(int)sort;next.speed_boost=(int)boost;next.install_mode=(int)mode;next.theme=(int)theme;next.language=(int)language;*p=next;return 0;'
    )

    replace_once(
        "src/ps4/preferences.c",
        'n=snprintf(bytes,sizeof(bytes),"version=6\\nlist_view=%d\\nsort_mode=%d\\nspeed_boost=%d\\ninstall_mode=%d\\ntheme=%d\\n",p->list_view,p->sort_mode,p->speed_boost,p->install_mode,p->theme);',
        'n=snprintf(bytes,sizeof(bytes),"version=7\\nlist_view=%d\\nsort_mode=%d\\nspeed_boost=%d\\ninstall_mode=%d\\ntheme=%d\\nlanguage=%d\\n",p->list_view,p->sort_mode,p->speed_boost,p->install_mode,p->theme,p->language);'
    )

    replace_once(
        "src/ps4/console_render.h",
        "int speed_boost,preferences_unsaved,install_mode,direct_download,settings_context,settings_index,theme;uint64_t animation_ms;\n    int theme_choice;",
        "int speed_boost,preferences_unsaved,install_mode,direct_download,settings_context,settings_index,theme,language;uint64_t animation_ms;\n    int theme_choice,language_choice;"
    )

    replace_once(
        "src/ps4/console_render.h",
        "enum { PSMTP_SETTINGS_SPEED, PSMTP_SETTINGS_INSTALL, PSMTP_SETTINGS_THEME, PSMTP_SETTINGS_DOWNLOAD, PSMTP_SETTINGS_DOWNLOAD_MODE, PSMTP_SETTINGS_UPDATE, PSMTP_SETTINGS_RESET, PSMTP_SETTINGS_COUNT };",
        "enum { PSMTP_SETTINGS_SPEED, PSMTP_SETTINGS_INSTALL, PSMTP_SETTINGS_THEME, PSMTP_SETTINGS_LANGUAGE, PSMTP_SETTINGS_DOWNLOAD, PSMTP_SETTINGS_DOWNLOAD_MODE, PSMTP_SETTINGS_UPDATE, PSMTP_SETTINGS_RESET, PSMTP_SETTINGS_COUNT };"
    )

    replace_once(
        "src/ps4/main.c",
        '#include "preferences.h"\n#include "notify.h"',
        '#include "preferences.h"\n#include "ui_draw.h"\n#include "notify.h"'
    )

    replace_once(
        "src/ps4/main.c",
        "int toolbar_focus,sort_mode,preview_pause,settings_open,settings_index,theme;",
        "int toolbar_focus,sort_mode,preview_pause,settings_open,settings_index,theme,language;"
    )

    replace_once(
        "src/ps4/main.c",
        "app.list_view=p.list_view;app.sort_mode=p.sort_mode;psmtp_stream_boost_set(p.speed_boost);app.install_mode=p.install_mode;app.theme=p.theme;app.direct_download=0;",
        "app.list_view=p.list_view;app.sort_mode=p.sort_mode;psmtp_stream_boost_set(p.speed_boost);app.install_mode=p.install_mode;app.theme=p.theme;app.language=p.language;ui_draw_language(app.language);app.direct_download=0;"
    )

    replace_once(
        "src/ps4/main.c",
        "psmtp_preferences p={app.list_view,app.sort_mode,psmtp_stream_boost_get(),app.install_mode,app.theme};",
        "psmtp_preferences p={app.list_view,app.sort_mode,psmtp_stream_boost_get(),app.install_mode,app.theme,app.language};"
    )

    replace_once(
        "src/ps4/main.c",
        "p.speed_boost==app.preferences.speed_boost && p.install_mode==app.preferences.install_mode && p.theme==app.preferences.theme)return;",
        "p.speed_boost==app.preferences.speed_boost && p.install_mode==app.preferences.install_mode && p.theme==app.preferences.theme && p.language==app.preferences.language)return;"
    )

    replace_once(
        "src/ps4/main.c",
        "psmtp_stream_boost_set(defaults.speed_boost);app.install_mode=defaults.install_mode;app.theme=defaults.theme;receiver_mode(0);",
        "psmtp_stream_boost_set(defaults.speed_boost);app.install_mode=defaults.install_mode;app.theme=defaults.theme;app.language=defaults.language;ui_draw_language(app.language);receiver_mode(0);"
    )

    replace_once(
        "src/ps4/main.c",
        "visible.theme=app.theme;",
        "visible.theme=app.theme;visible.language=app.language;ui_draw_language(app.language);"
    )

    replace_once(
        "src/ps4/main.c",
        "psmtp_console_selection menu={.theme_choice=app.theme};",
        "psmtp_console_selection menu={.theme_choice=app.theme,.language_choice=app.language};"
    )

    replace_once(
        "src/ps4/main.c",
        "if(menu.index!=PSMTP_SETTINGS_THEME)menu.theme_choice=app.theme;",
        "if(menu.index!=PSMTP_SETTINGS_THEME)menu.theme_choice=app.theme;\n"
        "        if(menu.index!=PSMTP_SETTINGS_LANGUAGE)menu.language_choice=app.language;"
    )

    replace_once(
        "src/ps4/main.c",
        "if(settings && menu.index==PSMTP_SETTINGS_THEME && (buttons&(ORBIS_PAD_BUTTON_LEFT|ORBIS_PAD_BUTTON_RIGHT))){\n"
        "            int offset=buttons&ORBIS_PAD_BUTTON_LEFT?-1:1;\n"
        "            menu.theme_choice=(menu.theme_choice+offset+PSMTP_THEME_COUNT)%PSMTP_THEME_COUNT;\n"
        "        }",
        "if(settings && menu.index==PSMTP_SETTINGS_THEME && (buttons&(ORBIS_PAD_BUTTON_LEFT|ORBIS_PAD_BUTTON_RIGHT))){\n"
        "            int offset=buttons&ORBIS_PAD_BUTTON_LEFT?-1:1;\n"
        "            menu.theme_choice=(menu.theme_choice+offset+PSMTP_THEME_COUNT)%PSMTP_THEME_COUNT;\n"
        "        }\n"
        "        if(settings && menu.index==PSMTP_SETTINGS_LANGUAGE && (buttons&(ORBIS_PAD_BUTTON_LEFT|ORBIS_PAD_BUTTON_RIGHT))){\n"
        "            int offset=buttons&ORBIS_PAD_BUTTON_LEFT?-1:1;\n"
        "            menu.language_choice=(menu.language_choice+offset+PSMTP_LANGUAGE_COUNT)%PSMTP_LANGUAGE_COUNT;\n"
        "        }"
    )

    replace_once(
        "src/ps4/main.c",
        "if(settings && menu.index==PSMTP_SETTINGS_THEME){app.theme=menu.theme_choice;save_preferences();continue;}",
        "if(settings && menu.index==PSMTP_SETTINGS_THEME){app.theme=menu.theme_choice;save_preferences();continue;}\n"
        "                if(settings && menu.index==PSMTP_SETTINGS_LANGUAGE){app.language=menu.language_choice;ui_draw_language(app.language);save_preferences();continue;}"
    )

    replace_once(
        "src/ps4/console_render.c",
        'static const char *const labels[]={"Speed Boost","Installation Mode","Theme","Direct Download","Transfer Mode","Check for Updates","Restore Default"};\n'
        '    static const char *const themes[PSMTP_THEME_COUNT]={"Light","Dark","Classic","Glass"};',
        'static const char *const labels[]={"Speed Boost","Installation Mode","Theme","Language","Direct Download","Transfer Mode","Check for Updates","Restore Default"};\n'
        '    static const char *const themes[PSMTP_THEME_COUNT]={"Light","Dark","Classic","Glass"};\n'
        '    static const char *const languages[PSMTP_LANGUAGE_COUNT]={"English","Русский"};'
    )

    replace_once(
        "src/ps4/console_render.c",
        "int y=256+row++*92,chosen=selected==(size_t)i;",
        "int y=236+row++*84,chosen=selected==(size_t)i;"
    )

    replace_once(
        "src/ps4/console_render.c",
        "        if(i==PSMTP_SETTINGS_INSTALL || i==PSMTP_SETTINGS_DOWNLOAD_MODE){",
        "        if(i==PSMTP_SETTINGS_LANGUAGE){\n"
        "            for(int option=0;option<PSMTP_LANGUAGE_COUNT;++option){\n"
        "                int x=842+option*150;\n"
        "                int active_language=option==panel->language;\n"
        "                int focused=chosen && option==panel->language_choice;\n"
        "                if(active_language || focused)ui_box(x,y+22,138,46,6,active_language?RGB(58,55,60):0,focused?WHITE:LINE,focused?3:1);\n"
        "                ui_center(x,y+27,25,138,languages[option],active_language || focused?WHITE:MUTED);\n"
        "            }\n"
        "        }\n"
        "        if(i==PSMTP_SETTINGS_INSTALL || i==PSMTP_SETTINGS_DOWNLOAD_MODE){"
    )

    replace_once(
        "src/ps4/console_render.c",
        '    else if(selected==PSMTP_SETTINGS_THEME){settings_copy(1242,362,28,580,4,"Press Left or Right to highlight a theme. Press Cross to apply it.",WHITE);}',
        '    else if(selected==PSMTP_SETTINGS_THEME){settings_copy(1242,362,28,580,4,"Press Left or Right to highlight a theme. Press Cross to apply it.",WHITE);}\n'
        '    else if(selected==PSMTP_SETTINGS_LANGUAGE){settings_copy(1242,362,28,580,4,"Choose the interface language. Press Left or Right to select, then press Cross to apply.",WHITE);\n'
        '        settings_copy(1242,544,27,580,3,"The language choice is saved with your other app settings.",MUTED);}'
    )

    replace_once(
        "src/ps4/console_render.c",
        'selected==PSMTP_SETTINGS_THEME?"Apply":selected==PSMTP_SETTINGS_UPDATE?"Check":',
        'selected==PSMTP_SETTINGS_THEME || selected==PSMTP_SETTINGS_LANGUAGE?"Apply":selected==PSMTP_SETTINGS_UPDATE?"Check":'
    )

    replace_once(
        "src/ps4/console_render.c",
        'if(selected==PSMTP_SETTINGS_INSTALL || selected==PSMTP_SETTINGS_THEME)controller(456,979,UI_BTN_DPAD,selected==PSMTP_SETTINGS_THEME?"Highlight theme":"Change mode");',
        'if(selected==PSMTP_SETTINGS_INSTALL || selected==PSMTP_SETTINGS_THEME || selected==PSMTP_SETTINGS_LANGUAGE)controller(456,979,UI_BTN_DPAD,selected==PSMTP_SETTINGS_THEME?"Highlight theme":selected==PSMTP_SETTINGS_LANGUAGE?"Choose language":"Change mode");'
    )

    replace_once(
        "src/ps4/ui_draw.h",
        "void ui_draw_theme(int);",
        "void ui_draw_theme(int);\nvoid ui_draw_language(int);\nconst char *ui_translate(const char *);"
    )

    pairs = [
        ("Settings","Настройки"),
        ("Finding devices...","Поиск устройств..."),
        ("Earlier devices above","Выше — другие устройства"),
        ("More devices below","Ниже — другие устройства"),
        ("Sort: %s","Сортировка: %s"),
        ("%zu selected","Выбрано: %zu"),
        ("%zu items","Элементов: %zu"),
        ("Speed Boost","Ускорение передачи"),
        ("Installation Mode","Режим установки"),
        ("Theme","Тема"),
        ("Language","Язык"),
        ("Direct Download","Прямая загрузка"),
        ("Transfer Mode","Режим передачи"),
        ("Check for Updates","Проверить обновления"),
        ("Restore Default","Сбросить настройки"),
        ("Light","Светлая"),
        ("Dark","Тёмная"),
        ("Classic","Классическая"),
        ("Glass","Стекло"),
        ("English","Английский"),
        ("Русский","Русский"),
        ("On","Вкл."),
        ("Off","Выкл."),
        ("Fast (Default)","Быстро (по умолч.)"),
        ("From Phone","С телефона"),
        ("Wireless","По Wi-Fi"),
        ("USB","USB"),
        ("USB Storage","USB-накопитель"),
        ("Internal Storage","Внутреннее хранилище"),
        ("Apply","Применить"),
        ("Back","Назад"),
        ("Cancel","Отмена"),
        ("Change","Изменить"),
        ("Change mode","Сменить режим"),
        ("Choose","Выбрать"),
        ("Check","Проверить"),
        ("Restore","Сбросить"),
        ("Toggle","Переключить"),
        ("Clear","Очистить"),
        ("Open","Открыть"),
        ("Hide","Скрыть"),
        ("Show","Показать"),
        ("Options","Опции"),
        ("Highlight theme","Выбор темы"),
        ("Choose language","Выбор языка"),
        ("Multi-select","Выбор нескольких"),
        ("Toggle selection","Выбрать"),
        ("Name","Имя"),
        ("Size","Размер"),
        ("Modified","Изменён"),
        ("Type","Тип"),
        ("Items","Элементы"),
        ("Folder","Папка"),
        ("Destination","Назначение"),
        ("Source","Источник"),
        ("Full path","Полный путь"),
        ("Dimensions","Размеры"),
        ("Duration","Длительность"),
        ("Content ID","ID контента"),
        ("Title","Название"),
        ("Properties","Свойства"),
        ("Diagnostics","Диагностика"),
        ("Saved diagnostics","Диагностика сохранена"),
        ("Copy","Копировать"),
        ("Move","Переместить"),
        ("Paste","Вставить"),
        ("Rename","Переименовать"),
        ("Delete","Удалить"),
        ("New Folder","Новая папка"),
        ("Extract","Извлечь"),
        ("Compress","Сжать"),
        ("Create","Создать"),
        ("Save","Сохранить"),
        ("Pause","Пауза"),
        ("Play","Воспроизвести"),
        ("Confirm","Подтвердить"),
        ("Exit PSMTP","Выйти из PSMTP"),
        ("Nothing selected","Ничего не выбрано"),
        ("Name hidden","Имя скрыто"),
        ("This folder is empty","Папка пуста"),
        ("Size unavailable","Размер недоступен"),
        ("Unavailable","Недоступно"),
        ("Not counted","Не учитывается"),
        ("None","Нет"),
        ("Connect a phone or USB drive to begin.","Подключите телефон или USB-накопитель."),
        ("Phone ready to browse","Телефон готов к просмотру"),
        ("Finding connected devices...","Поиск подключённых устройств..."),
        ("Reading folder...","Чтение папки..."),
        ("Checking source...","Проверка источника..."),
        ("Verifying...","Проверка..."),
        ("Preparing storage...","Подготовка хранилища..."),
        ("Preparing installation...","Подготовка установки..."),
        ("Installing package...","Установка пакета..."),
        ("Integrity check in progress.","Выполняется проверка целостности."),
        ("Saving download...","Сохранение загрузки..."),
        ("Saving verified file...","Сохранение проверенного файла..."),
        ("Finishing transfer...","Завершение передачи..."),
        ("Receiving over USB...","Получение по USB..."),
        ("Receiving over the LAN...","Получение по локальной сети..."),
        ("Waiting for system progress...","Ожидание данных от системы..."),
        ("Scanning selected items...","Сканирование выбранных элементов..."),
        ("Encrypting archive…","Шифрование архива…"),
        ("Extracting archive…","Извлечение архива…"),
        ("Compressing…","Сжатие…"),
        ("Writing the completed archive…","Запись готового архива…"),
        ("Finishing 7-Zip…","Завершение 7-Zip…"),
        ("Checking for updates","Проверка обновлений"),
        ("Checking for updates...","Проверка обновлений..."),
        ("Software update","Обновление программы"),
        ("Downloading update","Загрузка обновления"),
        ("The app will open normally if no update is available.","Если обновление не найдено, приложение откроется обычно."),
        ("Check Firebase for a newer version of VantaLink Explorer.","Проверить наличие новой версии VantaLink Explorer."),
        ("The verified PKG will be saved in /data/pkg.","Проверенный PKG будет сохранён в /data/pkg."),
        ("Changes could not be saved. Check storage access.","Не удалось сохранить изменения. Проверьте доступ к хранилищу."),
        ("Your choices are saved for the next launch.","Настройки сохраняются для следующего запуска."),
        ("Changes apply now and are saved. Your files and folders are kept.","Изменения применяются и сохраняются. Ваши файлы и папки останутся на месте."),
        ("Reset your app settings to their original values.","Вернуть настройки приложения к исходным значениям."),
        ("Press Left or Right to highlight a theme. Press Cross to apply it.","Нажмите влево или вправо для выбора темы. Нажмите X для применения."),
        ("Choose the interface language. Press Left or Right to select, then press Cross to apply.","Выберите язык интерфейса. Влево или вправо — выбор, X — применить."),
        ("The language choice is saved with your other app settings.","Выбранный язык сохраняется вместе с настройками приложения."),
        ("Choose the method for installing packages. Fast mode is recommended for most setups and is the default.","Выберите способ установки пакетов. Для большинства случаев рекомендуется быстрый режим."),
        ("Direct mode reads the PKG from your phone. Keep networking enabled and your phone connected.","Прямой режим читает PKG с телефона. Не отключайте сеть и телефон."),
        ("Fast mode copies phone PKGs to internal storage first, then installs them. Internal and USB sources stay the same.","Быстрый режим сначала копирует PKG телефона во внутреннюю память, затем устанавливает его."),
        ("Faster transfers from compatible phones. Also applies to phone PKGs in both installation modes.","Ускоряет передачу с совместимых телефонов. Работает и при обоих режимах установки."),
        ("If a transfer fails, turn this off. Reconnect your phone, then retry.","Если передача не удалась, отключите параметр, переподключите телефон и повторите."),
        ("Choose USB or Wireless in Transfer Mode below.","Выберите USB или Wi-Fi в пункте «Режим передачи» ниже."),
        ("Turn on to receive downloads from the JetBird App.","Включите, чтобы получать загрузки из приложения JetBird."),
        ("Starts Off each time you open the app.","При каждом запуске отключено."),
        ("Files are saved in /psmtp/Downloads/. Use Wireless to keep browsing your phone over USB File Transfer while downloading.","Файлы сохраняются в /psmtp/Downloads/. Используйте Wi-Fi, чтобы продолжать просмотр телефона во время загрузки."),
        ("USB ready. Start a download in the JetBird App.","USB готов. Начните загрузку в приложении JetBird."),
        ("Connect and unlock your Android phone.","Подключите и разблокируйте телефон Android."),
        ("Waiting for a local IPv4 connection. Join the same network as your phone.","Ожидание локального IPv4-подключения. Подключитесь к одной сети с телефоном."),
        ("Enter this six-digit code on your phone.","Введите этот шестизначный код на телефоне."),
        ("Allow pairing","Разрешить сопряжение"),
        ("Controller guide","Управление"),
        ("X: open. Circle: back. Triangle / Options: context menu.","X — открыть. Круг — назад. Треугольник / Options — меню действий."),
        ("L1 / R1 Pages","L1 / R1 — страницы"),
        ("L2 / R2: previous / next phone storage. Touchpad: refresh.","L2 / R2 — предыдущее / следующее хранилище телефона. Тачпад — обновить."),
        ("L3: Grid / List. L1 / R1: previous / next page.","L3 — сетка / список. L1 / R1 — предыдущая / следующая страница."),
        ("D-pad Scroll","Крестовина — прокрутка"),
        ("Cross  Open     Circle  Cancel","X — открыть     Круг — отмена"),
        ("Circle  Cancel","Круг — отмена"),
        ("R3 Details","R3 — сведения"),
        ("Copy complete.","Копирование завершено."),
        ("Copy cancelled.","Копирование отменено."),
        ("Copy started. Keep source and destination connected.","Копирование начато. Не отключайте источник и назначение."),
        ("Copy stopped. Check the app for details.","Копирование остановлено. Подробности — в приложении."),
        ("Move complete.","Перемещение завершено."),
        ("Move cancelled.","Перемещение отменено."),
        ("Move started. Keep source and destination connected.","Перемещение начато. Не отключайте источник и назначение."),
        ("Move stopped. Check the app for details.","Перемещение остановлено. Подробности — в приложении."),
        ("Transfer continues. X shows progress; Circle cancels.","Передача продолжается. X — ход выполнения; Круг — отмена."),
        ("Keep PSMTP open while installing.","Не закрывайте PSMTP во время установки."),
        ("Keep PSMTP open and your phone connected.","Не закрывайте PSMTP и не отключайте телефон."),
        ("Keep the app open and the source connected during installation.","Не закрывайте приложение и не отключайте источник во время установки."),
        ("Please wait","Подождите"),
        ("Paused","Приостановлено"),
        ("Playback ended.","Воспроизведение завершено."),
        ("Playing","Воспроизводится"),
        ("Volume %u%%","Громкость %u%%"),
        ("Please check the destination and try again.","Проверьте папку назначения и повторите попытку."),
        ("Select an item on writable storage to rename it.","Для переименования выберите элемент в доступном для записи хранилище."),
        ("Select a supported archive to extract.","Выберите поддерживаемый архив для извлечения."),
        ("This folder is empty. Circle goes back.","Папка пуста. Круг — назад."),
        ("Press Circle to go back.","Нажмите Круг, чтобы вернуться."),
        ("Circle cancels at a completed operation. Keep both devices connected.","Круг отменяет после завершения текущей операции. Не отключайте устройства."),
        ("Archive created","Архив создан"),
        ("Archive extracted","Архив извлечён"),
        ("Archive operation cancelled","Операция с архивом отменена"),
        ("Archive operation failed","Ошибка операции с архивом"),
        ("Archive password","Пароль архива"),
        ("Archive format","Формат архива"),
        ("Archive name","Имя архива"),
        ("Compression level","Уровень сжатия"),
        ("Output folder","Папка назначения"),
        ("Output storage","Хранилище назначения"),
        ("Wrong password. Try again","Неверный пароль. Повторите попытку"),
        ("Enter a valid archive name.","Введите допустимое имя архива."),
        ("Enter a valid, shorter archive name.","Введите допустимое более короткое имя архива."),
        ("The archive is damaged or contains unsafe entries.","Архив повреждён или содержит небезопасные элементы."),
        ("This archive's encryption method is unsupported.","Метод шифрования этого архива не поддерживается."),
        ("There is not enough free storage.","Недостаточно свободного места."),
        ("Select a file or folder first.","Сначала выберите файл или папку."),
        ("Select an item to rename.","Выберите элемент для переименования."),
        ("A destination name already exists.","Элемент с таким именем уже существует."),
        ("A file or folder already uses this name.","Файл или папка с таким именем уже существует."),
        ("Folder created.","Папка создана."),
        ("Folder refreshed.","Папка обновлена."),
        ("Could not open this folder","Не удалось открыть эту папку"),
        ("Could not open file","Не удалось открыть файл"),
        ("Could not create folder. Check storage access and free space.","Не удалось создать папку. Проверьте доступ и свободное место."),
        ("Could not open that folder. Check storage access.","Не удалось открыть папку. Проверьте доступ к хранилищу."),
        ("Could not sort this folder. Refresh and retry.","Не удалось отсортировать папку. Обновите и повторите."),
        ("Refresh failed. Check the device and retry.","Не удалось обновить. Проверьте устройство и повторите."),
        ("Refreshing connected devices...","Обновление подключённых устройств..."),
        ("Unlock your phone and choose File Transfer.","Разблокируйте телефон и выберите «Передача файлов»."),
        ("Phone unavailable. Unlock it, select File Transfer and reopen the device.","Телефон недоступен. Разблокируйте его, выберите «Передача файлов» и откройте устройство снова."),
        ("Phone disconnected. Copy or cut an item again after reconnecting.","Телефон отключён. После подключения снова скопируйте или вырежьте элемент."),
        ("USB drive disconnected. Switched to internal storage.","USB-накопитель отключён. Переключено на внутреннюю память."),
        ("USB drive unavailable. Switched to internal storage.","USB-накопитель недоступен. Переключено на внутреннюю память."),
        ("No internet connection","Нет подключения к интернету"),
        ("Storage is full.","Хранилище заполнено."),
        ("Storage unavailable","Хранилище недоступно"),
        ("Insufficient storage space","Недостаточно места в хранилище"),
        ("Not enough PS4 storage for installation. Source PKG preserved.","Недостаточно места на PS4 для установки. Исходный PKG сохранён."),
        ("Installation successful","Установка завершена успешно"),
        ("Installation cancelled. Source PKG preserved.","Установка отменена. Исходный PKG сохранён."),
        ("Installation failed. Source PKG preserved; check PS4 Notifications.","Не удалось установить. Исходный PKG сохранён; проверьте уведомления PS4."),
        ("PKG installed successfully.","PKG успешно установлен."),
        ("Package installed successfully.","Пакет успешно установлен."),
        ("Direct Install completed.","Прямая установка завершена."),
        ("Direct Install stopped. Check the package and PS4 Notifications.","Прямая установка остановлена. Проверьте пакет и уведомления PS4."),
        ("Defaults restored","Настройки сброшены"),
        ("Defaults could not be saved","Не удалось сохранить настройки"),
        ("Default settings restored.","Настройки по умолчанию восстановлены."),
        ("Your app settings have been restored.\nThe changes have been saved.","Настройки приложения восстановлены.\nИзменения сохранены."),
        ("Default settings are active for this session.\nCheck storage access and try again.","Настройки по умолчанию действуют в этом сеансе.\nПроверьте доступ к хранилищу и повторите попытку."),
        ("Default settings have been saved.\nRefresh the folder to update its order.","Настройки по умолчанию сохранены.\nОбновите папку, чтобы изменить порядок."),
        ("Defaults saved. Refresh the folder to update its order.","Настройки сохранены. Обновите папку, чтобы применить порядок."),
        ("Choice applied, but preferences could not be saved. Check storage access.","Выбор применён, но настройки не сохранены. Проверьте доступ к хранилищу."),
        ("Preferences unavailable; using defaults. Change an option to save new choices.\n","Настройки недоступны; используются значения по умолчанию. Измените параметр, чтобы сохранить выбор.\n"),
        ("Could not check for updates.\nCheck your connection and the Firebase release configuration.","Не удалось проверить обновления.\nПроверьте подключение и настройки Firebase."),
        ("The update connection is busy.\nTry again after the current transfer finishes.","Подключение обновления занято.\nПовторите попытку после завершения передачи."),
        ("Update download cancelled.\nThe app will open normally.","Загрузка обновления отменена.\nПриложение откроется в обычном режиме."),
        ("The update could not be downloaded or verified.\n\nCheck the connection and available storage.\nThe app will open normally.","Не удалось загрузить или проверить обновление.\n\nПроверьте подключение и свободное место.\nПриложение откроется в обычном режиме."),
        ("Copy from phone, then install.","Скопируйте с телефона, затем установите."),
        ("Copy the PKG to internal storage, then install it.","Сначала скопируйте PKG во внутреннюю память, затем установите."),
        ("Install directly from phone.","Установить прямо с телефона."),
        ("Install without an extra PKG copy on internal storage.","Установка без дополнительного копирования PKG во внутреннюю память."),
        ("Install this package?","Установить этот пакет?"),
        ("Confirm package installation.","Подтвердите установку пакета."),
        ("The source PKG stays on your device.","Исходный PKG останется на вашем устройстве."),
        ("The saved package stays available until installation finishes.","Сохранённый пакет останется доступен до завершения установки."),
        ("Existing files are preserved. Every copied file is verified.","Существующие файлы сохраняются. Каждый скопированный файл проверяется."),
        ("Items are removed from the source after their copies verify.","Элементы удаляются из источника только после проверки копий."),
        ("This permanently deletes the selected files and folders.\nCircle returns to the selection.","Выбранные файлы и папки будут удалены навсегда.\nКруг — вернуться к выбору."),
        ("There is no recycle bin. Verify your selection before continuing.","Корзины нет. Проверьте выбранные элементы перед продолжением."),
        ("This file will be deleted permanently.","Этот файл будет удалён навсегда."),
        ("The folder and all its contents will be deleted.","Папка и всё её содержимое будут удалены."),
        ("Cross","X"),
        ("Circle","Круг"),
        ("Triangle","Треугольник"),
        ("Square","Квадрат"),
        ("D-pad","Крестовина"),
        ("Update","Обновить")
    ]

    table = "static const struct {const char *en,*ru;} ui_translations[]={\n"
    table += "".join(
        f"    {{{json.dumps(en, ensure_ascii=False)},{json.dumps(ru, ensure_ascii=False)}}},\n"
        for en, ru in pairs
    )
    table += "};\n"

    replace_once(
        "src/ps4/ui_draw.c",
        "static int theme=PSMTP_THEME_CLASSIC;\n",
        "static int theme=PSMTP_THEME_CLASSIC;\n"
        "static int ui_language=PSMTP_LANGUAGE_ENGLISH;\n" + table +
        "void ui_draw_language(int choice){ui_language=choice>=PSMTP_LANGUAGE_ENGLISH && choice<PSMTP_LANGUAGE_COUNT?choice:PSMTP_LANGUAGE_ENGLISH;}\n"
        "const char *ui_translate(const char *text){\n"
        "    if(!text || ui_language!=PSMTP_LANGUAGE_RUSSIAN)return text;\n"
        "    for(size_t i=0;i<sizeof(ui_translations)/sizeof(ui_translations[0]);++i)\n"
        "        if(!strcmp(text,ui_translations[i].en))return ui_translations[i].ru;\n"
        "    return text;\n"
        "}\n"
    )

    replace_once(
        "src/ps4/ui_draw.c",
        'void ui_text(int x,int y,int px,int width,const char *s,uint32_t c) {psmtp_font_draw(pixels,x,y,px,width,s?s:"",c);}\n'
        'void ui_center(int x,int y,int px,int width,const char *s,uint32_t c) {int text=psmtp_font_width(s,px);ui_text(x+(text<width?(width-text)/2:0),y,px,width,s,c);}',
        'void ui_text(int x,int y,int px,int width,const char *s,uint32_t c) {psmtp_font_draw(pixels,x,y,px,width,ui_translate(s?s:""),c);}\n'
        'void ui_center(int x,int y,int px,int width,const char *s,uint32_t c) {const char *shown=ui_translate(s?s:"");int text=psmtp_font_width(shown,px);ui_text(x+(text<width?(width-text)/2:0),y,px,width,shown,c);}'
    )

    replace_once(
        "src/ps4/console_render.c",
        "char copy[512];size_t n=0;int line=0;if(!s) return;",
        "char copy[512];size_t n=0;int line=0;if(!s) return;s=ui_translate(s);"
    )

    replace_once(
        "src/ps4/console_render.c",
        "char line[256];size_t used=0;int row=0;\n    while(*text",
        "char line[256];size_t used=0;int row=0;text=ui_translate(text);\n    while(*text"
    )

    replace_once(
        "src/ps4/system_dialog.c",
        '#include "system_dialog.h"\n#include "psmtp/mtp.h"',
        '#include "system_dialog.h"\n#include "ui_draw.h"\n#include "psmtp/mtp.h"'
    )

    replace_once(
        "src/ps4/system_dialog.c",
        "if(!message || strlen(message)>=512 || dialog)return MTP_STATE;if(pump && pump(user))return MTP_CANCELLED;",
        "if(!message || dialog)return MTP_STATE;message=ui_translate(message);if(strlen(message)>=512)return MTP_LIMIT;if(pump && pump(user))return MTP_CANCELLED;"
    )

    replace_once(
        "src/ps4/system_dialog.c",
        'dialog->buttons.first="Update";dialog->buttons.second="Cancel";',
        'dialog->buttons.first=ui_translate("Update");dialog->buttons.second=ui_translate("Cancel");'
    )

    replace_once(
        "src/ps4/notify.c",
        '#include "notify.h"\n#include "psmtp/mtp.h"',
        '#include "notify.h"\n#include "ui_draw.h"\n#include "psmtp/mtp.h"'
    )

    replace_once(
        "src/ps4/notify.c",
        "if(!text || !*text)return MTP_STATE;n=strlen(text);",
        "if(!text || !*text)return MTP_STATE;text=ui_translate(text);n=strlen(text);"
    )


# Bundle the exact changed source files so they can also be saved separately.
changed = [
    "src/ps4/preferences.h",
    "src/ps4/preferences.c",
    "src/ps4/console_render.h",
    "src/ps4/console_render.c",
    "src/ps4/main.c",
    "src/ps4/ui_draw.h",
    "src/ps4/ui_draw.c",
    "src/ps4/system_dialog.c",
    "src/ps4/notify.c"
]

source_zip = ROOT / "russian-source-files.zip"

with zipfile.ZipFile(source_zip, "w", zipfile.ZIP_DEFLATED) as archive:
    for relative in changed:
        archive.write(ROOT / relative, relative)

print("Russian localization applied.")
print("Updated files:", len(changed))
print(
    "Translation entries:",
    len(pairs) if pairs else "already applied"
)
print("Source archive:", source_zip.name)
