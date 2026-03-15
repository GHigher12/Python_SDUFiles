from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

# -------------------------- 配置参数 --------------------------
# 浏览器驱动路径（替换为你的ChromeDriver路径）
DRIVER_PATH = r"E:\02_Ychui_Files\Google\Chrome\Application\chromedriver.exe"
# Flyme账号密码（替换为你的账号）
FLYME_ACCOUNT = "19506114961"
FLYME_PASSWORD = "ych1026+-"
# 目标短信发送号码
TARGET_PHONE = "95566"
# 保存的CSV文件名
CSV_FILE = "95566_sms.csv"

# -------------------------- 初始化浏览器 --------------------------
# 配置Chrome选项（无头模式可选，注释则显示浏览器）
chrome_options = webdriver.ChromeOptions()
# chrome_options.add_argument("--headless")  # 无头模式（不显示浏览器窗口）
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
service = Service(executable_path=DRIVER_PATH)
driver = webdriver.Chrome(service=service, options=chrome_options)
driver.implicitly_wait(10)  # 隐式等待10秒
wait = WebDriverWait(driver, 20)  # 显式等待20秒


# -------------------------- 登录Flyme账号 --------------------------
def login_flyme():
    driver.get("https://cloud.flyme.cn/browser/sms-list.jsp")
    print("正在打开登录页面...")

    # 等待账号输入框加载，输入账号
    account_input = wait.until(
        EC.presence_of_element_located((By.ID, "account"))  # 假设账号输入框ID为account（需按实际页面调整）
    )
    account_input.send_keys(FLYME_ACCOUNT)

    # 输入密码
    pwd_input = driver.find_element(By.ID, "password")  # 假设密码输入框ID为password（需按实际页面调整）
    pwd_input.send_keys(FLYME_PASSWORD)

    # 勾选协议（若有）
    agree_checkbox = driver.find_element(By.ID, "agree")  # 假设协议勾选框ID为agree（需按实际页面调整）
    if not agree_checkbox.is_selected():
        agree_checkbox.click()

    # 点击登录按钮
    login_btn = driver.find_element(By.ID, "loginBtn")  # 假设登录按钮ID为loginBtn（需按实际页面调整）
    login_btn.click()

    # 等待登录成功（判断短信列表是否加载）
    wait.until(
        EC.presence_of_element_located((By.CLASS_NAME, "sms-item"))  # 假设短信项class为sms-item（需按实际页面调整）
    )
    print("登录成功！开始提取短信...")


# -------------------------- 提取95566短信 --------------------------
def extract_95566_sms():
    sms_list = []
    page = 1

    while True:
        # 提取当前页面所有短信项
        sms_items = driver.find_elements(By.CLASS_NAME, "sms-item")  # 需按实际页面的短信项标签调整
        new_sms_count = 0

        for item in sms_items:
            try:
                # 提取发送号码（需按实际页面的号码标签路径调整）
                sender = item.find_element(By.CLASS_NAME, "sms-sender").text.strip()  # 假设发送号码class为sms-sender
                # 提取短信内容（需按实际页面的内容标签路径调整）
                content = item.find_element(By.CLASS_NAME, "sms-content").text.strip()  # 假设内容class为sms-content
                # 提取发送时间（需按实际页面的时间标签路径调整）
                send_time = item.find_element(By.CLASS_NAME, "sms-time").text.strip()  # 假设时间class为sms-time

                # 筛选95566的短信
                if sender == TARGET_PHONE:
                    sms_list.append({
                        "发送号码": sender,
                        "发送时间": send_time,
                        "短信内容": content
                    })
                    new_sms_count += 1
            except Exception as e:
                print(f"提取单条短信失败：{e}")
                continue

        print(f"第{page}页提取完成，新增{new_sms_count}条95566短信，累计{len(sms_list)}条")

        # 终止条件：已获取1368条，或无更多页面
        if len(sms_list) >= 1368:
            sms_list = sms_list[:1368]  # 截取前1368条
            print(f"已获取目标1368条短信，停止提取")
            break

        # 尝试点击下一页（需按实际页面的下一页按钮标签调整）
        try:
            next_btn = driver.find_element(By.CLASS_NAME, "next-page")  # 假设下一页按钮class为next-page
            if next_btn.is_enabled():
                next_btn.click()
                page += 1
                time.sleep(2)  # 等待页面加载
            else:
                print("已无更多页面，提取结束")
                break
        except Exception as e:
            print(f"无下一页或点击失败：{e}")
            break

    return sms_list


# -------------------------- 保存为CSV --------------------------
def save_to_csv(sms_data):
    df = pd.DataFrame(sms_data)
    df.to_csv(CSV_FILE, index=False, encoding="utf-8-sig")  # utf-8-sig支持中文显示
    print(f"短信已保存到 {CSV_FILE}，共{len(sms_data)}条")


# -------------------------- 主程序 --------------------------
if __name__ == "__main__":
    try:
        login_flyme()
        sms_data = extract_95566_sms()
        save_to_csv(sms_data)
    except Exception as e:
        print(f"程序出错：{e}")
    finally:
        driver.quit()  # 关闭浏览器