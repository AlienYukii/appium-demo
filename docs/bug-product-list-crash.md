# 商品列表：點擊第 2 個或第 7 個以後的商品，App 閃退

| 項目 | 內容 |
|---|---|
| 嚴重程度 | 高：多數商品無法查看，也就無法購買 |
| 發生頻率 | 每次都會發生 |
| App 版本 | My Demo App 2.3.0（27） |
| 裝置 | ASUS Zenfone 8，Android 13 |
| 發現日期 | 2026-12-14，2026-12-16 確認觸發條件 |

## 重現步驟

1. 清除 App 資料後開啟 App，停在商品列表（預設排序：名稱 A 到 Z）。
2. 點擊第 2 個商品「Sauce Labs Backpack (green)」的圖片。

**預期結果**：進入該商品的商品頁。

**實際結果**：App 閃退，回到手機桌面。

## 觸發條件

閃退與商品在列表上的**位置**有關，與是哪個商品無關。

| 列表位置 | 結果 | 錯誤 |
|---|---|---|
| 第 1、3、4、5、6 個 | 正常進入商品頁 | |
| 第 2 個 | 閃退 | `NullPointerException` |
| 第 7 到 14 個 | 閃退 | `ArrayIndexOutOfBoundsException` |

第 15 個以後沒有逐一測試，依下方原因推測也會閃退。

排除的因素：

- **登入狀態**：登入後點擊第 2 個商品，同樣閃退。
- **特定商品**：排序改為名稱 Z 到 A 後，第 2 個變成「Test.allTheThings() T-Shirt (turquoise)」，點擊後閃退；第 1 和第 3 個正常。

## 錯誤紀錄

第 2 個商品：

```
java.lang.NullPointerException: Attempt to invoke virtual method 'int java.lang.Integer.intValue()' on a null object reference
    at com.saucelabs.mydemoapp.android.view.fragments.ProductCatalogFragment.lambda$setAdapter$0$ProductCatalogFragment(ProductCatalogFragment.java:156)
```

第 7 個商品（同一行程式）：

```
java.lang.ArrayIndexOutOfBoundsException: length=6; index=6
    at com.saucelabs.mydemoapp.android.view.fragments.ProductCatalogFragment.lambda$setAdapter$0$ProductCatalogFragment(ProductCatalogFragment.java:156)
```

## 原因

App 是開源的，[`ProductCatalogFragment.java`](https://github.com/saucelabs/my-demo-app-android/blob/2.3.0/app/src/main/java/com/saucelabs/mydemoapp/android/view/fragments/ProductCatalogFragment.java) 用商品的位置去讀一個只有 6 格的陣列：

```java
final Integer[] meta = new Integer[] {
        0, null, 2, 3, 4, 5 // null is an intentionally introduced bug for demos
};
...
bundle.putString("meta", "" + meta[position].intValue());
```

- 第 2 格是 `null`，讀取時發生 `NullPointerException`。註解說明這是為了展示而刻意加入的。
- 陣列只有 6 格，第 7 個以後的商品會超出範圍。註解沒有提到這一點。

## 對自動化測試的影響

目前的測試都點擊第 1 個商品，不受影響。之後若要測試其他商品或排序，需避開會閃退的位置，或將這些案例標記為已知問題。
