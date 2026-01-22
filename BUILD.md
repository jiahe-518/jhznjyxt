# 智能校验系统 - 打包说明

## 打包为可执行文件

本文档介绍如何将智能校验系统打包为可执行的EXE文件（Windows）或独立可执行文件（Linux/Mac）。

## 前置要求

1. **Python环境**：Python 3.8 或更高版本
2. **Tesseract OCR引擎**（用于OCR功能）
3. **PyInstaller**：Python打包工具

## 打包步骤

### 方法一：使用打包脚本（推荐）

#### Windows

1. 进入 `build` 目录
2. 双击运行 `build.bat`
3. 等待打包完成
4. 在 `dist` 目录找到生成的 `IntelligentValidationSystem.exe`

#### Linux/Mac

```bash
cd build
./build.sh
```

### 方法二：手动打包

#### 1. 安装依赖

```bash
pip install -r requirements.txt
```

#### 2. 使用PyInstaller打包

##### Windows (单文件EXE)

```bash
pyinstaller --onefile --windowed --name IntelligentValidationSystem main.py
```

##### Windows (文件夹模式 - 推荐)

```bash
pyinstaller --onedir --windowed --name IntelligentValidationSystem main.py
```

##### 使用spec文件打包（完整配置）

```bash
cd build
pyinstaller intel_validation.spec
```

## 打包选项说明

### PyInstaller常用参数

- `--onefile`：打包为单个可执行文件
- `--onedir`：打包为文件夹（包含exe和依赖）
- `--windowed`：不显示控制台窗口（仅GUI）
- `--console`：显示控制台窗口（便于调试）
- `--clean`：清理之前的构建缓存
- `--name NAME`：指定生成的可执行文件名
- `--icon ICON`：指定图标文件

### spec文件配置

`build/intel_validation.spec` 包含完整的打包配置：

- 包含配置文件和数据目录
- 隐式导入PyQt5等依赖
- 生成无控制台窗口的单文件EXE

## 打包后文件结构

### 单文件模式 (onefile)
```
dist/
└── IntelligentValidationSystem.exe
```

### 文件夹模式 (onedir)
```
dist/
└── IntelligentValidationSystem/
    ├── IntelligentValidationSystem.exe
    ├── config/
    │   └── config.ini
    ├── data/
    │   ├── input/
    │   ├── output/
    │   └── templates/
    └── _internal/  # 依赖库文件
```

## 运行打包后的程序

### Windows

直接双击 `IntelligentValidationSystem.exe` 即可运行。

### Linux/Mac

```bash
./IntelligentValidationSystem
```

## Tesseract OCR配置

打包后的程序仍需要Tesseract OCR引擎支持。有以下两种方式：

### 方式一：用户自行安装

在用户机器上安装Tesseract：

**Windows:**
1. 下载安装：https://github.com/UB-Mannheim/tesseract/wiki
2. 安装到默认路径或修改 `config/config.ini` 中的 `tesseract_path`

**Linux:**
```bash
sudo apt-get install tesseract-ocr tesseract-ocr-chi-sim
```

**Mac:**
```bash
brew install tesseract tesseract-lang
```

### 方式二：打包时包含Tesseract（高级）

修改spec文件，添加Tesseract二进制文件和数据文件：

```python
datas=[
    ("/path/to/tesseract.exe", "."),
    ("/path/to/tessdata", "tessdata"),
    ("config", "config"),
]
```

## 常见问题

### 1. 打包后无法运行

- 检查是否安装了所有依赖
- 使用 `--console` 参数重新打包查看错误信息
- 检查杀毒软件是否拦截了EXE文件

### 2. OCR功能不工作

- 确认Tesseract已正确安装
- 检查 `config/config.ini` 中的路径配置
- 确认中文语言包已安装

### 3. 文件过大

- 使用UPX压缩：在spec文件中设置 `upx=True`
- 排除不需要的模块：在 `excludes=[]` 中添加

### 4. 权限问题（Linux/Mac）

```bash
chmod +x IntelligentValidationSystem
```

### 5. 找不到配置文件

确保配置文件和数据文件夹在正确的位置：
- 单文件模式：配置文件需要在EXE同目录
- 文件夹模式：配置文件已在打包时包含

## 打包优化建议

### 减小文件大小

1. 排除不必要的模块
```python
excludes=["tkinter", "matplotlib", "scipy"],
```

2. 使用UPX压缩
```python
upx=True,
```

3. 精简依赖库
- 使用 `opencv-python-headless` 替代 `opencv-python`
- 检查并移除未使用的包

### 提高启动速度

使用文件夹模式（onedir）而非单文件模式（onefile），启动速度更快。

### 添加数字签名（Windows）

```bash
signtool sign /f certificate.pfx /p password IntelligentValidationSystem.exe
```

## 分发打包结果

### Windows

1. 将 `dist/IntelligentValidationSystem.exe` 打包为ZIP
2. 创建安装包使用NSIS或Inno Setup
3. 使用代码签名证书避免安全警告

### Linux/Mac

1. 创建AppImage（Linux）
2. 创建DMG（Mac）
3. 使用标准包管理器格式（deb/rpm）

## 自动化打包

### GitHub Actions示例

```yaml
name: Build EXE
on: [push]
jobs:
  build:
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
      - run: pip install -r requirements.txt
      - run: cd build && pyinstaller intel_validation.spec
      - uses: actions/upload-artifact@v2
        with:
          name: exe
          path: dist/*.exe
```

## 清理打包文件

```bash
# 清理构建缓存
pyinstaller --clean

# 删除构建目录
rm -rf build/ dist/
```

## 参考资源

- PyInstaller文档：https://pyinstaller.org/
- Tesseract OCR：https://github.com/tesseract-ocr/tesseract
- PyQt5文档：https://www.riverbankcomputing.com/static/Docs/PyQt5/
