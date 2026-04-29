Temporary_content_sharing

一个简易的跨网文本分享工具

# 服务端

## 前言

开发时，使用 python v3.11.9 ，其他版本未测试，无法保证适用性。

## 项目介绍

简易的文本分享工具，支持生成4位口令、通过口令查询文本内容。

## 环境

windows 10
python v3.11.9

## 安装依赖

本项目依赖于以下几个Python包，请确保它们已安装在您的环境中。可以通过运行以下命令来安装这些依赖项：

安装依赖前置，默认python自动安装了pip服务：

```Shell
python -m ensurepip --upgrade
python -m pip install --upgrade pip
```

依赖安装命令：

```Shell
pip install pyinstaller
```

使用requirements.txt文件来管理依赖关系，可以将上述命令中的包名添加到该文件中，然后通过以下命令一次性安装所有依赖

`pip install -r requirements.txt`

打包命令

```Shell
pyinstaller app_console.spec
```

# Web端

## 运行步骤
1. 启动后端服务（确保地址与api.js中的API_BASE一致）
2. 安装依赖：`npm install`
3. 启动前端：
   - 开发环境：`npm run dev`
   - 生产环境：`npm run build` 后，用`python -m http.server 8080`启动

## 注意事项
- 后端需提供 `/api/query`（POST，传token）和 `/api/generate`（POST，传content）接口
- 接口返回格式需包含：code（200为成功）、msg（提示信息）、data（业务数据）


# Git操作

## 在命令行创建一个新的仓库
```
echo "# temporary_content_sharing" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/x2288809/temporary_content_sharing.git
git push -u origin main
```

## 从命令行推送已有的仓库
```
git remote add origin https://github.com/x2288809/temporary_content_sharing.git
git branch -M main
git push -u origin main
```
