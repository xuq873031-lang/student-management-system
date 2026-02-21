import json
import os

class Storage:
    FILE_NAME = 'data.json'
    
    @classmethod
    def load_data(cls):
        if not os.path.exists(cls.FILE_NAME):
            return []
            
        with open(cls.FILE_NAME,'r',encoding='utf-8') as f:
            return json.load(f)
        
    @classmethod
    def save_data(cls,data):
        with open(cls.FILE_NAME,'w',encoding='utf-8') as f:
            json.dump(data,f,ensure_ascii=False,indent=4) 
