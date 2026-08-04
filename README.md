# stable_diffusion_lora_manager_smallmi_260805
 This program is used to visualize and organize .safetensors collections. It displays a list showing the existence of files with the same filename, including .safetensors, .json, .png, .preview, and .html files. It also allows users to select files and move them all at once for deletion or other organizational actions.

用來可視化.safetensors集合並且整理的程式，用以清單顯示相同檔案名稱底下 .safetensors、.json、.png、.preview、.html檔案的檔案是否存在，並且可用勾選方式一次性移動所有勾選檔案的方式，進行刪除或其他整理行為

![image](https://github.com/SmallMix/stable_diffusion_lora_manager_smallmi_260805/blob/fda63bb8a09b2ebba2c71568ab97e455e0e28d77/image/I2wC1XM.png)

===

# 🎨 LoRA Manager

一個專門整理 **Stable Diffusion LoRA** 的小工具。

它可以自動把同名的 LoRA 檔案整理在一起，顯示預覽圖，並快速篩選、勾選與搬移 LoRA。

---

## ✨ 功能特色

- 自動整理同名 LoRA 檔案
- 支援 `.safetensors`
- 支援 `.png`
- 支援 `.preview.png`
- 支援 `.json`
- 支援 `.html`
- 預覽圖顯示
- 關鍵字搜尋
- 大小排序
- 日期排序
- 批次勾選
- 批次移動
- 開啟所在資料夾
- 中英雙語介面

---

## 📂 支援的檔案格式

例如：

```text
AnimeGirlXL.safetensors
AnimeGirlXL.preview.png
AnimeGirlXL.json
AnimeGirlXL.html
```

程式會自動整理成：

```text
AnimeGirlXL
```

顯示為同一筆資料。

---

## 🚀 使用方式

### 1. 選擇 LoRA 資料夾

點擊：

```text
選擇LoRA資料夾
(Select LoRA Folder)
```

選擇你的：

```text
models/Lora
```

資料夾。

---

### 2. 瀏覽 LoRA

點選左側清單中的 LoRA。

右側會自動顯示：

```text
預覽圖 (Preview)
```

方便確認內容。

---

### 3. 搜尋

在搜尋框輸入關鍵字：

```text
anime
```

只顯示符合條件的 LoRA。

---

## ✅ 勾選方式

因為 LoRA 數量可能很多，所以提供快速操作。

### 方式一：雙擊

```text
滑鼠左鍵雙擊
```

即可：

```text
勾選 / 取消勾選
```

---

### 方式二：Space

先選中 LoRA：

```text
↑ ↓
```

移動到目標項目。

再按：

```text
Space
```

即可：

```text
勾選 / 取消勾選
```

---

### 方式三：Enter

選中 LoRA 後按：

```text
Enter
```

即可：

```text
勾選 / 取消勾選
```

---

### 方式四：全選

按：

```text
全選
(Select All)
```

全部勾選。

---

### 方式五：取消全選

按：

```text
取消全選
(Unselect All)
```

全部取消勾選。

---

## 🖼 預覽圖

支援：

```text
.preview.png
```

以及：

```text
.png
```

若同時存在：

```text
.preview.png
```

會優先顯示。

---

## ⌨️ 快捷鍵

| 按鍵 | 功能 |
|--------|--------|
| ↑ | 上一個 LoRA |
| ↓ | 下一個 LoRA |
| Space | 勾選 / 取消勾選 |
| Enter | 勾選 / 取消勾選 |
| 滑鼠雙擊 | 勾選 / 取消勾選 |

切換 LoRA 時：

```text
預覽圖會自動更新
```

---

## 📦 搬移 LoRA

### Step 1

選擇：

```text
選擇目標資料夾
(Select Target Folder)
```

---

### Step 2

勾選要搬移的 LoRA

---

### Step 3

按：

```text
移動選取項目
(Move Selected)
```

程式會自動把相關檔案一起搬移。

例如：

```text
AnimeGirlXL.safetensors
AnimeGirlXL.preview.png
AnimeGirlXL.json
AnimeGirlXL.html
```

會一起移動。

---

## 📋 欄位說明

| 欄位 | 說明 |
|--------|--------|
| 選取 | 是否勾選 |
| 名稱 | LoRA 名稱 |
| 修改日期 | 最後修改時間 |
| 大小(MB) | 檔案總大小 |
| LoRA | 是否存在 `.safetensors` |
| PNG | 是否存在 `.png` |
| JSON | 是否存在 `.json` |
| HTML | 是否存在 `.html` |
| PREVIEW | 是否存在 `.preview.png` |

---

## 💡 小技巧

- 點一下可預覽
- 雙擊即可勾選
- Space 可快速勾選
- Enter 可快速勾選
- ↑ ↓ 可快速瀏覽 LoRA
- 點欄位標題可排序
- 預覽圖會自動縮放

---

## 🎯 最簡單的使用流程

```text
選擇 LoRA 資料夾
        ↓
瀏覽預覽圖
        ↓
勾選想整理的 LoRA
        ↓
選擇目標資料夾
        ↓
移動選取項目
```

完成 ✅
