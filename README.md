# DOTA2 转转转自动化游戏脚本

基于 Python + 视觉识别 + 纯外部键鼠模拟的 DOTA2 转转转模式自动化脚本，用于本地房间练习，不存在合规风险。

## 技术栈

- **截图**：mss（高速截图）
- **键鼠模拟**：pynput（纯外部模拟）
- **视觉识别**：OpenCV + EasyOCR（模板匹配/颜色识别/文字识别）
- **窗口管理**：pygetwindow + win32api
- **其他**：numpy（图像处理）

## 核心功能

1. **自动锁定 DOTA2 游戏窗口**：支持全屏/窗口化自适应
2. **按区域截图**：针对不同游戏界面区域进行精准截图
3. **像素级颜色判断**：识别游戏元素的颜色特征
4. **图像文字识别**：识别游戏内文字，支持指定区域识别
5. **游戏内弹窗检测**：自动检测并关闭活动弹窗
6. **鼠标平滑移动**：模拟人类操作，防止行为检测
7. **回合等待机制**：识别游戏加载界面，检测游戏开始/结束状态
8. **自动选择游戏模式和难度**：根据配置自动选择游戏设置
9. **自动选择符文和奖励**：在指定回合自动选择符文和奖励
10. **自动管理资源**：自动检测金币和钻石数量，智能购买英雄
11. **自动合成神话英雄**：按顺序执行合成操作
12. **自动开始战斗**：检测战斗按钮并自动点击开始
13. **30回合完整流程**：自动执行完整的30回合游戏流程

## 项目结构

```
dota2_automation/
├── main.py                # 主脚本
├── config.py              # 配置文件
├── requirements.txt       # 依赖文件
├── ui.py                  # UI界面
├── 启动UI.bat             # 启动UI的批处理文件
├── modules/
│   ├── game_running_manager.py    # 游戏运行管理模块
│   ├── game_settings_manager.py   # 游戏设置管理模块
│   ├── game_state.py              # 游戏状态判断模块
│   ├── input.py                   # 键鼠模拟模块
│   ├── main_loop.py               # 主循环模块
│   ├── state_manager.py           # 状态管理模块
│   ├── vision.py                  # 视觉识别模块
│   └── window_manager.py          # 窗口管理模块
└── test/                 # 测试目录
    ├── captures/         # 截图目录
    ├── test_individual_regions.py   # 测试单个区域
    └── test_regions.py              # 测试区域
```

## 安装依赖

1. 确保已安装 Python 3.7 或更高版本
2. 安装依赖包：

```bash
pip install -r requirements.txt
```

3. 安装 Tesseract OCR 引擎（用于文字识别功能）：
   - 下载 Tesseract OCR 安装包：[https://github.com/UB-Mannheim/tesseract/wiki](https://github.com/UB-Mannheim/tesseract/wiki)
   - 安装时选择添加到系统 PATH
   - 重启计算机以应用环境变量更改

## 使用方法

### 方法一：直接运行主脚本

1. 启动 DOTA2 游戏
2. 运行主脚本：

```bash
python main.py
```

3. 脚本会自动识别 DOTA2 窗口并开始执行自动化操作

### 方法二：通过 UI 界面运行

1. 双击运行 `启动UI.bat` 文件
2. 在 UI 界面中设置游戏参数
3. 点击「开始运行」按钮

## 配置说明

在 `config.py` 文件中，你可以调整以下配置：

### 基本配置
- `WINDOW_TITLE`：DOTA2 窗口标题
- `SCREENSHOT_INTERVAL`：截图间隔
- `DEBUG`：调试模式
- `DEBUG_SHOW_IMAGE`：显示调试图像

### 游戏设置
- `DEFAULT_GAME_MODE`：默认游戏模式
- `DEFAULT_GAME_DIFFICULTY`：默认游戏难度
- `DEFAULT_LEVEL`：默认关卡

### 游戏界面区域配置
- `GAME_INTERFACE_REGIONS`：游戏界面各个区域的坐标配置，包括：
  - 活动弹窗区域
  - 符文选择区域
  - 奖励选择区域
  - 金币和钻石区域
  - 钻石商店区域
  - 英雄购买区域
  - 开始战斗区域
  - 返回关卡选择区域

### 回合执行配置
- `ROUND_EXECUTION`：配置各功能在哪些回合执行

### 鼠标操作配置
- `MOUSE_MOVE_SPEED`：鼠标移动速度
- `MOUSE_MOVE_JITTER`：鼠标移动抖动范围
- `CLICK_DELAY`：点击延迟范围
- `KEY_PRESS_DELAY`：按键延迟范围

### 超时配置
- `LOADING_TIMEOUT`：加载超时时间
- `GAME_START_TIMEOUT`：游戏开始超时时间

## 工作流程

1. **初始化**：查找并锁定 DOTA2 游戏窗口
2. **状态检测**：检测当前游戏状态（ready/loading/game/ended）
3. **游戏设置**：在 ready 状态下选择游戏模式和难度
4. **加载等待**：在 loading 状态下等待加载完成
5. **游戏运行**：在 game 状态下执行游戏流程
   - 检测并关闭活动弹窗（第1回合）
   - 检查并选择符文（指定回合）
   - 检查并选择奖励（指定回合）
   - 管理资源（指定回合）
   - 合成神话英雄
   - 开始战斗
   - 等待回合结束
6. **游戏结束**：在 ended 状态下等待重新开始

## 注意事项

- 本脚本仅用于本地房间练习，不得用于在线匹配
- 遵守游戏服务条款
- 定期更新以适应游戏界面变化
- 运行脚本时，确保 DOTA2 窗口可见且未被最小化
- 首次运行时，可能需要调整 `config.py` 中的区域坐标以适应你的屏幕分辨率

## 扩展说明

你可以通过修改以下模块来扩展脚本功能：

1. **vision.py**：添加更复杂的视觉识别算法
2. **input.py**：添加更多键鼠操作
3. **game_state.py**：添加更精确的游戏状态判断
4. **game_running_manager.py**：添加更多游戏内策略逻辑
5. **ui.py**：改进用户界面

## 测试

运行测试脚本以验证模块功能：

```bash
python test/test_regions.py
```

## 免责声明

本脚本仅用于学习和研究目的，作者不对使用本脚本可能产生的任何后果负责。请合理使用，遵守相关法律法规和游戏服务条款。
