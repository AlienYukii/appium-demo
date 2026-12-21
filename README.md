# appium-demo

English | [繁體中文](README.zh-TW.md)

Android UI test automation with **Appium + pytest**, structured with the **Page Object Model (POM)**.

The app under test is Sauce Labs' [My Demo App](https://github.com/saucelabs/my-demo-app-android), pinned to v2.3.0 so every device runs the same build. The APK is not included in this repository; see [Run](#run) for the download step.

## Structure

```
appium-demo/
├── apps/mda.apk            # app under test (download separately)
├── pages/                  # Page layer: one file per screen
│   ├── base_page.py        # shared waits, clicks and text input
│   ├── page_manager.py     # single entry point to all pages
│   ├── aos/                # Android screens
│   │   ├── header_page.py             # top bar: cart icon and item count
│   │   ├── login_page.py              # login form and error message
│   │   ├── menu_page.py               # side menu
│   │   ├── products_page.py           # product list
│   │   ├── product_detail_page.py     # quantity and add to cart
│   │   ├── cart_page.py               # cart contents and checkout
│   │   ├── shipping_address_page.py   # checkout: shipping address
│   │   ├── payment_page.py            # checkout: card details
│   │   ├── review_order_page.py       # checkout: items and total
│   │   └── checkout_complete_page.py  # checkout: confirmation
│   └── ios/                # iOS screens (not implemented yet)
├── services/               # Service layer: multi-step flows
│   ├── auth_service.py     # log in
│   ├── cart_service.py     # pick a product, set quantity, add to cart
│   └── checkout_service.py # fill in address and payment forms
├── testcase/               # Test layer: the only place with assertions
│   ├── test_login.py
│   ├── test_cart.py
│   └── test_checkout.py
├── conftest.py             # Appium driver, shared fixtures, screenshot on failure
└── pytest.ini
```

| Layer | Responsible for | Does not contain |
|---|---|---|
| Page | Locators, single actions, `is_*` checks that return `True`/`False` | Assertions, multi-step flows |
| Service | Combining page actions into a flow, such as logging in | Locators, assertions |
| Test | Calling flows and asserting results | Locators, driver calls |

If a screen changes, only its page file needs updating.

## Test cases

| Test | Checks | Smoke |
|---|---|---|
| `test_open_login_page` | The menu opens the login screen | ✓ |
| `test_login_success` | A valid user lands on the product list and the menu shows Log Out | ✓ |
| `test_login_locked_user` | A locked-out user sees the error message | |
| `test_open_product_detail` | Tapping a product opens its detail screen | |
| `test_add_to_cart_updates_count` | The cart badge shows the quantity that was added | |
| `test_cart_shows_added_product` | The cart lists the right product and quantity | |
| `test_cart_remove_product` | Removing the product empties the cart | |
| `test_place_order` | End to end: log in, add to cart, enter address and payment, check the product and total (including shipping), place the order | ✓ |

Each test starts its own Appium session with cleared app data, so no login or cart is shared between tests.

The accounts are the public demo accounts shown on the app's login screen.

## Bug found in the app

Opening the 2nd product, or the 7th to 14th, crashes the app. See the [bug report](docs/bug-product-list-crash.md) (in Traditional Chinese) for reproduction steps, trigger conditions and root cause.

## Prerequisites

Install these once before running the tests.

| Tool | Needed for | Notes |
|---|---|---|
| Python 3.10+ | Running pytest | Python packages are listed in `requirements.txt` and installed in a virtual environment (see [Run](#run)) |
| Node.js (LTS) | Running the Appium server | Provides `npm`, which installs Appium |
| Appium 2.x | Driving the device | `npm install -g appium` |
| Appium `uiautomator2` driver | Automating Android | `appium driver install uiautomator2` |
| Android SDK | Talking to the device | Easiest via [Android Studio](https://developer.android.com/studio). Needs **Platform-Tools** (`adb`) and **Build-Tools** |
| Android device or emulator | Running the app | USB debugging or wireless debugging turned on |

Python packages (`requirements.txt`):

| Package | Purpose |
|---|---|
| `Appium-Python-Client` | Appium driver for Python |
| `selenium` | WebDriver support used by the Appium client |
| `pytest` | Test runner |
| `pytest-html` | HTML report with failure screenshots |

Environment setup:

- Set `ANDROID_HOME` to the SDK folder (on Windows: `%LOCALAPPDATA%\Android\Sdk`).
- Add `platform-tools` inside that folder to `PATH`, so `adb` works from any terminal.

Check the setup:

```bash
python --version
node --version
appium --version
adb devices        # the device should be listed as "device"
```

## Run

Download the APK into `apps/`:

```bash
mkdir apps
curl -L -o apps/mda.apk https://github.com/saucelabs/my-demo-app-android/releases/download/2.3.0/mda-2.3.0-27.apk
```

```bash
# Appium server (keep this terminal open)
npm install -g appium
appium driver install uiautomator2
appium
```

```bash
# In a second terminal
python -m venv venv
venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt

pytest                         # all tests
pytest -m smoke                # core flows only
```

Each run writes an HTML report to `reports/report.html`. When a test fails, a screenshot of the device at that moment is embedded in the report.

Stability check: all 8 tests passed in 3 consecutive runs on the same device, with no retries.

![HTML report: 8 tests passed](docs/images/test-report.png)

Optional environment variables:

| Variable | Default | Purpose |
|---|---|---|
| `DEVICE_UDID` | none | Which device to use when several are connected (see `adb devices`) |
| `APPIUM_URL` | `http://127.0.0.1:4723` | Appium server address |
