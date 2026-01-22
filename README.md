# 智能校验系统

一个集成了Tesseract OCR引擎、报告分析、智能纠错和图形化用户界面的完整系统，用于房产证与预评报告的全面比对分析和深度校验。

## 功能特性

### OCR文字识别
- 集成Tesseract OCR引擎进行高精度文字识别
- 支持中文和英文混合识别
- 智能图像预处理（去噪、二值化）提高识别率
- 房产证图片自动识别和信息提取

### 报告分析
- 智能解析预评报告内容
- 自动提取关键信息字段
- 日期和数字信息识别

### 智能校验
- 身份证号格式验证
- 建筑面积合理性校验
- 日期格式校验
- 必填字段完整性检查

### 比对分析
- 房产证与预评报告全面比对
- 差异检测和分类
- 匹配率计算

### 图形化界面
- 直观的PyQt5 GUI界面
- 分标签页设计，操作清晰
- 实时进度显示

## 安装步骤

### 1. 安装Python依赖

pip install -r requirements.txt

### 2. 安装Tesseract OCR引擎

Linux:
sudo apt-get install tesseract-ocr tesseract-ocr-chi-sim

macOS:
brew install tesseract tesseract-lang

Windows: 从 https://github.com/UB-Mannheim/tesseract/wiki 下载安装

### 3. 启动程序

python main.py


## 打包为可执行文件

### 快速打包（Windows）

1. 安装依赖：`pip install -r requirements.txt`
2. 进入build目录：`cd build`
3. 运行打包脚本：`build.bat`
4. 在 `dist/` 目录找到 `IntelligentValidationSystem.exe`

### 手动打包

```bash
# 安装打包工具
pip install pyinstaller

# 单文件EXE
pyinstaller --onefile --windowed --name IntelligentValidationSystem main.py

# 文件夹模式（推荐）
pyinstaller --onedir --windowed --name IntelligentValidationSystem main.py
```

### Linux/Mac打包

```bash
cd build
./build.sh
```

详细打包说明请查看 [BUILD.md](BUILD.md)
