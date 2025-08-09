# 菜品识别与食谱生成程序

这个程序能够从用户提供的图片中自动识别菜品，并生成相应的食谱。

## 功能介绍
1. 使用百度菜品识别API识别图片中的菜品
2. 使用LuckyColaAI的食谱菜谱大全API生成食谱
3. 输出识别的菜品名称、介绍和制作步骤

## 环境要求
- Python 3.6+ 
- 安装所需依赖：
  ```
  pip install requests
  ```

## 使用说明
1. 首先，你需要获取以下API密钥：
   - 百度AI平台的API Key和Secret Key（用于菜品识别）
   - LuckyColaAI的AppKey和UID（用于食谱生成）
2. 在config.py文件中填写相应Key和UID

3. 运行程序：
   ```
   python app.py
   ```

3. 按照提示输入你的API密钥和图片路径

## API获取方式
- 百度AI平台：访问 [百度AI开放平台](https://ai.baidu.com/) 注册账号并创建菜品识别应用
- LuckyColaAI：访问 [LuckyCola官网](https://luckycola.com.cn/) 注册账号并获取AppKey和UID

## 注意事项
1. 确保你的网络连接正常
2. 图片格式支持：jpg，bmp，png，jpeg
3. 图片大小不超过4M
4. 程序会自动处理图片并输出结果

## 示例
1. 待上传食物图片
![img1](uploads/img1.jpg)
2. 上传图片界面
![上传](imgs/上传菜品图像.png)
3. AI识别结果
![结果](imgs/识别菜品生成食谱结果.png)