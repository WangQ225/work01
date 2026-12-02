import os

from dotenv import load_dotenv

# 加载之前
print(os.getenv("MODEL"))  # 输出: None

load_dotenv()

# 加载之后
print(os.getenv("MODEL"))  # 输出: qwen-plus