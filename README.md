# Большой заголовок

## Подзаголовок

### ИНТРО

[**Pygame**](https://github.com/pygame/pygame)

#### Файлы ресурсов

- ball.png
- platform.png
- magic-ball.mp3

#### Запуск игры через терминал

Клонировать репозиторий:

```
git clone https://github.com/Tair228/pin-pong.git
```


Перейти в папку pin-pong:

```
cd pin-pong
```

Cоздать и активировать виртуальное окружение:

```
python -m venv venv
```

* Если у вас Linux/macOS

    ```
    source venv/bin/activate
    ```

* Windows (CMD)

    ```
    venv\Scripts\activate.bat
    ```
* Windows (PowerShell)

    ```
    .\venv\Scripts\Activate.ps1
    ```


Обновить установщик Python пакетов pip до последней доступной версии:

```
python3 -m pip install --upgrade pip
```

Установить pygame:

```
pip install pygame
```

Запустить исполняемый файл:

```
python main.py
```

#### Сборка игры в .exe

Проверить работу исполняемого файла:

```
python main.py
```

Установить библиотеку pyinstaller:

```
pip install pyinstaller
```

Запустить сборку:

```
pyinstaller --onefile --name "ping-pong" --noconsole --icon=ball.png --add-data "ball.png;." --add-data "magic-ball.mp3;." --add-data "platform.png;." main.py
```
#
