#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
import base64
import requests
import json
import config

cfg = config.Config()

class DishRecognitionAndRecipe:
    def __init__(self):
        # 百度AI配置
        self.baidu_api_key = cfg.baidu_api_key
        self.baidu_secret_key = cfg.baidu_secret_key
        self.baidu_access_token = cfg.baidu_access_token
        self.baidu_api_url = cfg.baidu_api_url
        
        # LuckyColaAI配置
        self.luckycola_api_url = cfg.luckycola_api_url
        self.luckycola_app_key = cfg.luckycola_app_key
        self.luckycola_uid = cfg.luckycola_uid
    
    def get_baidu_access_token(self):
        """获取百度AI的access_token"""
        url = f"https://aip.baidubce.com/oauth/2.0/token?grant_type=client_credentials&client_id={self.baidu_api_key}&client_secret={self.baidu_secret_key}"
        try:
            response = requests.post(url)
            if response.status_code == 200:
                result = response.json()
                self.baidu_access_token = result.get("access_token")
                return self.baidu_access_token
            else:
                print(f"获取百度access_token失败: {response.text}")
                return None
        except Exception as e:
            print(f"获取百度access_token异常: {str(e)}")
            return None
    
    def recognize_dish(self, image_path):
        """识别图片中的菜品"""
        if not self.baidu_access_token:
            self.get_baidu_access_token()
            if not self.baidu_access_token:
                return None
        
        try:
            # 读取图片并进行base64编码
            with open(image_path, "rb") as f:
                image_data = f.read()
                base64_image = base64.b64encode(image_data).decode("utf-8")
            
            # 构建请求参数
            params = {
                "image": base64_image,
                "top_num": 1  # 只返回最可能的一个结果
            }
            
            # 构建请求URL
            request_url = f"{self.baidu_api_url}?access_token={self.baidu_access_token}"
            headers = {"Content-Type": "application/x-www-form-urlencoded"}
            response = requests.post(request_url, data=params, headers=headers)
            
            if response.status_code == 200:
                result = response.json()
                if "result" in result and len(result["result"]) > 0:
                    return result["result"][0]["name"]
                else:
                    print(f"未识别到菜品: {result}")
                    return None
            else:
                print(f"菜品识别失败: {response.text}")
                return None
        except Exception as e:
            print(f"菜品识别异常: {str(e)}")
            return None
    
    def generate_recipe(self, dish_name):
        """根据菜品名称生成食谱"""
        try:
            # 构建请求参数
            params = {
                "foodTitle": dish_name,
                "appKey": self.luckycola_app_key,
                "uid": self.luckycola_uid
            }
            
            # 发送请求
            headers = {"Content-Type": "application/json"}
            response = requests.post(self.luckycola_api_url, json=params, headers=headers)
            
            if response.status_code == 200:
                result = response.json()
                if result["code"] == 0:
                    return result["data"]
                else:
                    print(f"食谱生成失败: {result["msg"]}")
                    return None
            else:
                print(f"食谱生成请求失败: {response.text}")
                return None
        except Exception as e:
            print(f"食谱生成异常: {str(e)}")
            return None
    
    def process_image(self, image_path):
        """处理图片: 识别菜品并生成食谱"""
        # 检查图片文件是否存在
        if not os.path.exists(image_path):
            print(f"图片文件不存在: {image_path}")
            return None
        
        # 识别菜品
        dish_name = self.recognize_dish(image_path)
        if not dish_name:
            print("菜品识别失败")
            return None
        
        print(f"识别到的菜品: {dish_name}")
        
        # 生成食谱
        print(f"正在为 {dish_name} 生成食谱...")
        recipe = self.generate_recipe(dish_name)
        
        return {
            "dish_name": dish_name,
            "recipe": recipe
        }

if __name__ == "__main__":
    # 创建实例
    drr = DishRecognitionAndRecipe()
    
    # 获取图片路径
    image_path = input("请输入图片路径: ")
    
    # 处理图片
    result = drr.process_image(image_path)
    
    if result:
        print("\n处理结果:")
        print(f"菜品名称: {result["dish_name"]}")
        
        recipe = result["recipe"]
        if recipe and "foodMenu" in recipe and len(recipe["foodMenu"]) > 0:
            menu = recipe["foodMenu"][0]
            print("\n菜品介绍:")
            print(menu["intro"])
            
            print("\n制作步骤:")
            for step in menu["steps"]:
                print(f"{step["index"]}. {step["content"]}")
        else:
            print("未找到相关食谱信息")
    else:
        print("处理失败")