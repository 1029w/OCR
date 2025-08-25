# 如何本地运行项目
## 1.创建虚拟环境
    python -m venv [虚拟环境名字:.venv]
    激活虚拟环境： .venv/Scripts/activate
## 2.安装依赖
    - 配置国内pip镜像 清华镜像
    - pip install -r requirements.txt
    -  python -m pip install paddlepaddle-gpu==3.1.1 -i https://www.paddlepaddle.org.cn/packages/stable/cu118/
    - pip install paddleocr
## 3.调用API
   -本地图片 用绝对路径
   -推理模型用一个