# 模式识别课程实验

本仓库整理了模式识别课程中的两个基础实验及大作业文档，主要涉及 PCA、数据白化和基于 Eigenfaces 的人脸识别。

## 项目结构

- `T1/`：使用 Python/NumPy 生成二维相关数据，完成 PCA 旋转与白化，并绘制结果。
- `T2/`：使用 C++ 与 OpenCV 实现 Eigenfaces 人脸识别，包含 Visual Studio 工程。
- `大作业/`：大作业实验笔记与 LaTeX 报告源文件。
- `T1&T2报告.pdf`、`大作业报告.pdf`：课程实验报告。

## 环境与运行

### T1：PCA 与白化

建议使用 Python 3.9 或更高版本：

```bash
python -m venv .venv
pip install -r requirements.txt
cd T1
python T1.py
```

程序会生成三幅实验结果图。

### T2：Eigenfaces 人脸识别

该工程使用 Visual Studio 和 OpenCV 2.4.9 的旧版 `contrib` 人脸识别接口。请先在本机配置 OpenCV 的头文件、库文件和运行时 DLL，再打开 `T2/T2.sln` 编译。

运行格式：

```text
T2.exe <人脸数据清单.csv> [输出目录]
```

数据清单每行格式为 `图片路径;类别编号`，可参考 `T2/faces.example.csv`。清单中的路径应按本机数据集位置修改。

## 未纳入版本控制的内容

为减小仓库体积并避免泄露本机路径，以下内容不会上传：

- ORL/AT&T 等训练数据集及 `.pgm` 图片；
- 本机数据清单 `T2/faces.csv`；
- Python 虚拟环境、缓存及可能产生的模型文件；
- Visual Studio 的 `Debug`、`Release`、`x64` 等编译产物；
- LaTeX 中间文件和构建目录；
- 课程原始要求、参考课件及重复文档。

Python 依赖记录在 `requirements.txt` 中；C++ 依赖需按上文说明单独配置。

