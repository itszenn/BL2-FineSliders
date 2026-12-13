# FineSliders

## Willow2 Mod Manager 3.8 설치 및 업데이트

1. 게임을 종료하세요. SDK가 없다면 [공식 설치 안내](https://bl-sdk.github.io/willow2-mod-db/)를 따르세요. 레거시 호환 기능은 켜 두세요.
2. [FineSliders.zip](https://github.com/itszenn/BL2-FineSliders/releases/latest/download/FineSliders.zip)을 내려받으세요.
3. 게임 설치 폴더에서 `Binaries`와 같은 위치에 있는 `sdk_mods`에 압축을 푸세요. 최종 경로는 `Borderlands 2/sdk_mods/FineSliders/__init__.py`입니다. 업데이트할 때는 `__init__.py`를 덮어쓰고 기존 `sensitivity.txt`는 유지하세요.
4. 게임을 실행하고 **Mods → FineSliders**에서 **By itszenn**과 **Enabled**를 확인하세요. 여기서 모드를 켜거나 끌 수 있습니다. 변경 후 옵션 메뉴를 다시 여세요.

**v1.0.0에서 모드 메뉴가 사라졌다면** 게임을 다시 실행하기 전에 기존 파일을 교체하세요. 이전 버전이 `Binaries/Win32/Mods`에 남아 있다면 FineSliders 폴더를 `sdk_mods`로 옮긴 뒤 업데이트하세요. 두 곳에 동시에 설치하지 마세요.

**구형 PythonSDK 0.7.10을 계속 사용한다면** `Binaries/Win32/Mods`에만 설치하세요.

## 사용 방법

- 비디오 설정에서 FOV를 120까지 1씩 조절할 수 있습니다.
- 키보드 및 마우스 설정에서 MOUSE SENSITIVITY (x0.1) 숫자에 0.1을 곱하면 실제 감도입니다. 10은 1.0, 11은 1.1, 25는 2.5입니다. 한 칸씩 바꾸려면 좌우 방향키를 사용하세요.
- 게임 프로필에는 정수 부분이 남습니다. 모드는 설치 폴더의 sensitivity.txt에 10배 정수를 저장합니다. 여러 캐릭터나 계정에서 같은 파일을 공유합니다. 쓰기 실패 시 Willow2의 `Binaries/Win32/Plugins/unrealsdk.log`에 Session only가 기록됩니다.
- 게임 종료 후 모드 설치 경로에서 FineSliders 폴더를 꺼내면 제거됩니다. 원래 범위로 돌아가려면 제거 전 게임에서 기본 범위 내 값을 선택하세요.

## 제작

[itszenn](https://github.com/itszenn)이 모드를 기획하고 게임에서 테스트했습니다. [OpenAI Codex](https://github.com/codex)가 슬라이더 구현과 테스트 코드 작성을 도왔습니다.

## 확인 방법

감도를 15로 맞춘 뒤 메뉴를 닫고 다시 열어 15가 유지되는지 확인합니다. 게임을 재시작한 뒤에도 동일한지 확인합니다. FOV도 120으로 설정하고 같은 방법으로 확인합니다. Willow2의 `Binaries/Win32/Plugins/unrealsdk.log`에 [FineSliders] Enabled와 해당 메뉴를 열 때 Slider 121 및 Slider 129가 기록됩니다.

개발용 모의 테스트는 작업 폴더에서 python -B test_sliders.py로 실행합니다.
