# 配置文件

class Config:
    # 窗口管理配置
    WINDOW_TITLE = "Dota 2"
    
    # 视觉识别配置
    SCREENSHOT_REGIONS = {
        "full": None,  # 全屏
        "loading": (0, 0, 1920, 1080),  # 加载界面区域
        "game": (0, 0, 1920, 1080),  # 游戏界面区域
    }
    
    # 颜色阈值配置
    COLOR_THRESHOLDS = {
        "loading_screen": [(0, 0, 0), (255, 255, 255)],  # 加载界面颜色范围
        "game_start": [(0, 0, 0), (255, 255, 255)],  # 游戏开始颜色范围
    }
    
    # 模板匹配配置
    TEMPLATE_MATCH_THRESHOLD = 0.8
    
    # 键鼠模拟配置
    MOUSE_MOVE_SPEED = 0.1  # 鼠标移动速度
    MOUSE_MOVE_JITTER = 2  # 鼠标移动抖动范围
    CLICK_DELAY = (0.1, 0.3)  # 点击延迟范围
    KEY_PRESS_DELAY = (0.05, 0.2)  # 按键延迟范围
    
    # 游戏状态判断配置
    LOADING_TIMEOUT = 60  # 加载超时时间（秒）
    GAME_START_TIMEOUT = 60  # 游戏开始超时时间（秒）
    
    # 性能配置
    SCREENSHOT_INTERVAL = 0.5  # 截图间隔（秒）
    
    # 调试配置
    DEBUG = False
    DEBUG_SHOW_IMAGE = False
    
    # 游戏配置
    GAME_MODES = {
        "幽暗森林": "幽暗森林",
        "挂机模式": "挂机模式",
        "渔人码头": "渔人码头"
    }
    DEFAULT_GAME_MODE = "渔人码头"
    
    # 各模式的关卡信息
    GAME_LEVELS = {
        "幽暗森林": list(range(1, 16)),  # 1-15关
        "挂机模式": [],  # 无关卡
        "渔人码头": list(range(1, 11))  # 1-10关
    }
    DEFAULT_LEVEL = 1
    
    # 难度信息
    GAME_DIFFICULTY = {
        0: "0",
        1: "1",
        2: "2",
        3: "3",
        4: "4",
        5: "5"
    }
    DEFAULT_GAME_DIFFICULTY = 5
    
    # 游戏状态识别区域
    GAME_STATE_REGIONS = {
        "ready": (1500, 900, 1700, 1000),
        "loading": (1500, 900, 1700, 1000),
        "game": (880, 941, 1028, 1013),
        "ended": (1500, 900, 1700, 1000)
    }
    
    # 游戏选择界面区域坐标
    GAME_SELECT_REGIONS = {
        # 游戏模式区域
        "modes": {
            "幽暗森林": (27, 218, 284, 319),
            "挂机模式": (25, 362, 284, 464),
            "渔人码头": (24, 503, 289, 605)
        },
        # 关卡选择区域
        "level": {
            "view": (657, 375, 923, 433),  # 关卡查看区域
            "left": (563, 157, 628, 235),  # 关卡左移区域
            "right": (956, 154, 1019, 236)  # 关卡右移区域
        },
        # 难度选择区域
        "difficulty": {
            0: (519, 268, 580, 343),
            1: (615, 268, 677, 341),
            2: (721, 269, 784, 339),
            3: (822, 266, 885, 343),
            4: (923, 273, 987, 349),
            5: (1021, 268, 1085, 341)
        },
        # 确定按钮区域
        "confirm": (1500, 900, 1700, 1000),
        "cancel": (1500, 900, 1700, 1000)
    }
    
    # 游戏界面区域坐标
    GAME_INTERFACE_REGIONS = {
        "back_to_level_select": [569, 959, 774, 1026],
        "close": [823, 960, 1021, 1025],
        "rotate": [880, 946, 1028, 1013],
        "select_rune": [876, 166, 1048, 211],
        "start_battle": [883, 215, 1043, 263],
        "rune_option_1": [328, 300, 655, 778],
        "rune_option_2": [776, 292, 1123, 773],
        "rune_option_3": [1260, 288, 1602, 778],
        "rune_close": [901, 824, 1016, 861],
        "hero_select_1": [7, 370, 243, 512],
        "hero_select_2": [6, 534, 237, 664],
        "hero_select_3": [11, 691, 242, 803],
        "pet_skill": [710, 961, 785, 1041],
        "open_diamond_shop": [1102, 948, 1200, 1041],
        "x1": [1248, 826, 1311, 859],
        "x2": [1254, 863, 1311, 892],
        "x3": [1252, 899, 1308, 929],
        "gold_amount": [872, 804, 944, 837],
        "diamond_amount": [968, 805, 1048, 838],
        "add_rare_hero": [649, 995, 772, 1031],
        "add_epic_hero": [814, 998, 929, 1028],
        "add_rare_equipment": [974, 998, 1092, 1028],
        "add_epic_equipment": [1136, 998, 1256, 1030],
        "close_diamond_shop": [1212, 761, 1282, 841],
        "diamond_shop_opened": [895, 721, 1019, 768],
        "game_exit": [355, 985, 502, 1041],
        "select_reward": [860, 293, 1058, 344],
        "reward_option_1": [596, 423, 815, 729],
        "reward_option_2": [846, 423, 1063, 732],
        "reward_option_3": [1103, 427, 1325, 732],
        "gold_challenge": [1266, 65, 1428, 113],
        "diamond_challenge": [1264, 122, 1427, 175],
        "expedition": [1070, 959, 1284, 1025],
        "equipment_crafting": [1721, 609, 1846, 657],
        "total_diamond": [881, 778, 1033, 819],
        "event_popup": [478, 254, 1440, 808],
        "close_event_popup": [1365, 283, 1419, 335]
    }
    
    # 回合执行配置
    # 指定各个方法在哪些回合执行，默认所有回合都执行
    ROUND_EXECUTION = {
        "check_and_select_rune": [1, 9, 11, 19, 21, 29],  # 符文选择回合
        "check_and_select_reward": [6, 16, 26],  # 奖励选择回合
        "manage_resources": [1, 5, 10, 15, 20, 25, 30]  # 资源管理回合
    }

# 导出配置实例
config = Config()
