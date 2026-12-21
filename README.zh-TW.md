# appium-demo

[English](README.md) | 繁體中文

使用 **Appium + pytest** 的 Android UI 自動化測試，以 **Page Object Model（POM，頁面物件模式）** 分層。

受測 App 是 Sauce Labs 的 [My Demo App](https://github.com/saucelabs/my-demo-app-android)，固定使用 v2.3.0，確保每台裝置跑的是同一個版本。APK 不放在這個 repo 裡，下載方式見 [執行](#執行)。

## 專案結構

```
appium-demo/
├── apps/mda.apk            # 受測 App（需另外下載）
├── pages/                  # Page 層：一個畫面一個檔案
│   ├── base_page.py        # 共用的等待、點擊與輸入
│   ├── page_manager.py     # 取得所有 Page 的單一入口
│   ├── aos/                # Android 畫面
│   │   ├── header_page.py             # 上方列：購物車圖示與數量
│   │   ├── login_page.py              # 登入表單與錯誤訊息
│   │   ├── menu_page.py               # 側邊選單
│   │   ├── products_page.py           # 商品列表
│   │   ├── product_detail_page.py     # 選數量、加入購物車
│   │   ├── cart_page.py               # 購物車內容與結帳
│   │   ├── shipping_address_page.py   # 結帳：收件地址
│   │   ├── payment_page.py            # 結帳：信用卡資料
│   │   ├── review_order_page.py       # 結帳：確認品項與總金額
│   │   └── checkout_complete_page.py  # 結帳：完成
│   └── ios/                # iOS 畫面（尚未實作）
├── services/               # Service 層：多步驟流程
│   ├── auth_service.py     # 登入
│   ├── cart_service.py     # 選商品、選數量、加入購物車
│   └── checkout_service.py # 填寫地址與付款資料
├── testcase/               # 測試層：唯一寫 assert 的地方
│   ├── test_login.py
│   ├── test_cart.py
│   └── test_checkout.py
├── conftest.py             # Appium driver、共用 fixture、失敗自動截圖
└── pytest.ini
```

| 層 | 負責 | 不放 |
|---|---|---|
| Page | locator、單一操作、回傳 `True`/`False` 的 `is_*` 判斷 | assert、多步驟流程 |
| Service | 把 Page 操作串成流程，例如登入 | locator、assert |
| 測試 | 呼叫流程並檢查結果 | locator、driver 操作 |

畫面有變動時，只需要修改對應的 Page 檔案。

## 測試案例

| 測試 | 檢查項目 | Smoke |
|---|---|---|
| `test_open_login_page` | 從選單可以進入登入頁 | ✓ |
| `test_login_success` | 有效帳號登入後回到商品列表，選單顯示 Log Out | ✓ |
| `test_login_locked_user` | 被鎖定的帳號會看到錯誤訊息 | |
| `test_open_product_detail` | 點商品可以進入商品頁 | |
| `test_add_to_cart_updates_count` | 購物車圖示顯示的數字等於加入的數量 | |
| `test_cart_shows_added_product` | 購物車裡的品項與數量正確 | |
| `test_cart_remove_product` | 移除商品後購物車變成空的 | |
| `test_place_order` | 完整下單流程：登入、加入購物車、填地址與付款資料、確認品項與總金額（含運費）、送出訂單 | ✓ |

每支測試都會開啟新的 Appium 連線並清除 App 資料，測試之間不共用登入狀態和購物車。

帳號是 App 登入頁上公開顯示的示範帳號。

## 發現的 App 問題

點擊商品列表的第 2 個，或第 7 到 14 個商品，App 會閃退。重現步驟、觸發條件與原因見 [bug 單](docs/bug-product-list-crash.md)。

## 事前準備

執行測試前，請先安裝以下工具（只需做一次）。

| 工具 | 用途 | 備註 |
|---|---|---|
| Python 3.10+ | 執行 pytest | Python 套件列在 `requirements.txt`，安裝在虛擬環境中（見 [執行](#執行)） |
| Node.js（LTS） | 執行 Appium 伺服器 | 內含 `npm`，用來安裝 Appium |
| Appium 2.x | 操控裝置 | `npm install -g appium` |
| Appium `uiautomator2` 驅動 | 自動化 Android | `appium driver install uiautomator2` |
| Android SDK | 與裝置溝通 | 最簡單的方式是安裝 [Android Studio](https://developer.android.com/studio)。需要 **Platform-Tools**（`adb`）和 **Build-Tools** |
| Android 裝置或模擬器 | 執行 App | 需開啟 USB 偵錯或無線偵錯 |

Python 套件（`requirements.txt`）：

| 套件 | 用途 |
|---|---|
| `Appium-Python-Client` | Python 版的 Appium 驅動 |
| `selenium` | Appium 用戶端使用的 WebDriver 支援 |
| `pytest` | 測試執行器 |
| `pytest-html` | HTML 報告，失敗時附上截圖 |

環境設定：

- 將 `ANDROID_HOME` 設為 SDK 資料夾（Windows 為 `%LOCALAPPDATA%\Android\Sdk`）。
- 將該資料夾內的 `platform-tools` 加進 `PATH`，這樣在任何終端機都能使用 `adb`。

確認環境：

```bash
python --version
node --version
appium --version
adb devices        # 裝置應顯示為 "device"
```

## 執行

將 APK 下載到 `apps/`：

```bash
mkdir apps
curl -L -o apps/mda.apk https://github.com/saucelabs/my-demo-app-android/releases/download/2.3.0/mda-2.3.0-27.apk
```

```bash
# Appium 伺服器（這個終端機要保持開著）
npm install -g appium
appium driver install uiautomator2
appium
```

```bash
# 在第二個終端機
python -m venv venv
venv\Scripts\activate          # macOS/Linux：source venv/bin/activate
pip install -r requirements.txt

pytest                         # 全部測試
pytest -m smoke                # 只跑核心流程
```

每次執行都會產生 HTML 報告 `reports/report.html`。測試失敗時，會把當下的裝置畫面截圖放進報告。

穩定性驗證：8 支測試在同一台裝置連跑 3 次全過，沒有使用 retry。

![HTML 報告：8 支測試通過](docs/images/test-report.png)

選用的環境變數：

| 變數 | 預設值 | 用途 |
|---|---|---|
| `DEVICE_UDID` | 無 | 連接多台裝置時，指定要用哪一台（用 `adb devices` 查看） |
| `APPIUM_URL` | `http://127.0.0.1:4723` | Appium 伺服器位址 |
