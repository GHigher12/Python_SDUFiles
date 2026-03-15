from selenium import webdriver

from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
from selenium.webdriver.chrome.service import Service

if __name__ == '__main__':

    option = webdriver.ChromeOptions()
    option.add_experimental_option('excludeSwitches', ['enable-automation'])
    option.add_experimental_option('useAutomationExtension', False)
    chromedriver_path = r"E:\02_Ychui_Files\Google\Chrome\Application\chromedriver.exe"
    # 创建一个Service对象，并传递chromedriver的路径
    service = Service(executable_path=chromedriver_path)
    browser = webdriver.Chrome(service=service,options=option)
    browser.execute_cdp_cmd('Page.addScriptToEvaluateOnNewDocument',
                            {'source': 'Object.defineProperty(navigator, "webdriver", {get: () => undefined})'
                             })
    # https: // www.wjx.cn / vm / OKZJqvb.aspx  #https://www.wjx.top/vm/mTsxkoo.aspx#
    while True:
        url = 'https://www.wjx.top/vm/Yop39xZ.aspx#'  # 问卷地址
        time_now = time.strftime("%H:%M:%S", time.localtime())
        # print(time_now)
        if time_now == "16:00:00":  # 自行修改时间
            browser.get(url)
            # browser.find_element(By.XPATH,"//div[contains(text(),'开始作答')]").click()

            # 问卷相关问题（根据问卷内容进行调整）
            # 1.姓名（填空题）
            text1 = 'xxxx'  # 名称
            browser.find_element(By.ID, "q1").send_keys(text1)
            # 2.学号（填空题）
            text2 = 'xxxxx'  # 学号
            browser.find_element(By.ID, "q2").send_keys(text2)
            # 3.班级（选择题）
            # js = 'document.getElementById("q3_3").click()'  # q3_1 为学硕1 q3_2 为学硕2 q3_3为专硕1 q3_4为专硕2
            # browser.execute_script(js)
            browser.find_element(By.XPATH, "//div[contains(text(),'专硕一班')]").click()
            time.sleep(0.5)
            # 模拟点击提交按钮

            browser.find_element(By.XPATH,"//div[contains(text(),'提交')]").click()

            # 模拟点击智能验证按钮
            print('去听讲座吧！')

