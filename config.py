class Config:
    def __init__(self):  
        self.baidu_api_key = ""  # 请替换为你的百度API Key
        self.baidu_secret_key = ""  # 请替换为你的百度Secret Key
        self.baidu_access_token = None
        self.baidu_api_url = "https://aip.baidubce.com/rest/2.0/image-classify/v2/dish"
        
        # LuckyColaAI配置
        self.luckycola_api_url = "https://luckycola.com.cn/food/getFoodMenu"
        self.luckycola_app_key = ""  # 请替换为你的LuckyCola AppKey
        self.luckycola_uid = ""  # 请替换为你的LuckyCola UID
