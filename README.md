# 텍스트 RPG (파이썬)

플레이어와 몬스터가 **번갈아 공격**하는 간단한 턴제 텍스트 RPG입니다.

## 여기에서 바로 다운로드

- 저장소 페이지: https://github.com/eyepoint2218/rpg-game
- 전체 소스 ZIP 바로 다운로드: https://github.com/eyepoint2218/rpg-game/archive/refs/heads/main.zip

> 위 ZIP을 내려받아 압축 해제한 뒤 `rpg_game.py`를 실행하거나, `build_exe.bat`로 EXE를 빌드하면 됩니다.

## 빠른 실행 요약

- **바로 실행(권장, Windows):** `dist/text_rpg.exe` 더블클릭
- **파이썬으로 실행:** 터미널에서 `python rpg_game.py`
- **EXE가 없으면:** `build_exe.bat` 더블클릭 후 `dist/text_rpg.exe` 실행

## 어떤 파일을 받아서 실행하면 되나요?

### 1) Windows에서 바로 실행하고 싶을 때 (Python 설치 없이)

아래 EXE 파일 **하나만** 있으면 됩니다.

- `dist/text_rpg.exe`

> 즉, 최종 실행 파일은 `text_rpg.exe` 입니다.

### 2) 소스 코드로 실행하고 싶을 때 (Python 필요)

아래 파일들을 받으면 됩니다.

- `rpg_game.py`
- (선택) `requirements.txt`  
  (`pyinstaller`는 EXE 빌드할 때만 필요하고, 게임 실행 자체에는 필수 아님)

실행 명령:

```bash
python rpg_game.py
```

## 로컬에서 EXE 만들기 (Windows)

### 방법 1) 배치 파일 사용 (가장 쉬움)

1. 아래 파일들을 같은 폴더에 둡니다.
   - `rpg_game.py`
   - `requirements.txt`
   - `build_exe.bat`
2. `build_exe.bat` 더블클릭
3. 빌드 완료 후 `dist/text_rpg.exe` 실행

### 방법 2) 수동 빌드

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m PyInstaller --onefile --name text_rpg rpg_game.py
```

생성 파일:

- `dist/text_rpg.exe`

## 게임 규칙

- 플레이어와 몬스터는 한 턴씩 번갈아 공격합니다.
- 공격력은 최소/최대 범위에서 랜덤으로 결정됩니다.
- 한쪽 HP가 0이 되면 전투 종료.
