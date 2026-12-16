# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

### Menu chính và menu phụ

| Tình huống | Input | Output |
|---|---|---|
| Menu chính hợp lệ | chuỗi 1...5 | chạy chức năng tương ứng; 5 thì thoát |
| Menu chính sai ("x", "0", "6", rỗng) | chuỗi bất kỳ | Lựa chọn không hợp lệ. rồi in lại menu chính, không dừng |
| Menu phụ (chức năng 1) sai | chuỗi khác "1", "2" | Lựa chọn không hợp lệ. rồi về menu chính |

### Bảng theo chức năng

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1a. Xem toàn bộ** | cách xem = "1" (str) | Dòng to_text: KH101 -> KH102 -> ... -> None, dòng sau Tổng: <n> khách | Danh sách rỗng: to_text của danh sách rỗng và Tổng: 0 khách (không lỗi) |
| **1b. Xem một trang 3 khách** | cách xem = "2"; vị trí bắt đầu start (str → int) | Tối đa 3 dòng dạng <vị trí>. <mã>, ví dụ 4. KH104 / 5. KH105 | **Bẫy 3** trang cuối: bắt đầu ở n-1 chỉ in 2 dòng, bắt đầu ở n in 1 dòng, không lỗi. **Bẫy 4**: start = 0, > n, hoặc không phải số nguyên → thông báo vị trí sai **[đúng chữ theo đề]**, giới hạn in theo n hiện tại (ví dụ "1 đến 5"). Danh sách rỗng → thông báo danh sách trống **[đúng chữ theo đề]** |
| **2. Khách đặt cọc** (thêm cuối) | mã khách code (str) | Chuẩn hóa chữ hoa (kh106 → KH106), thêm vào cuối: Đã nhận cọc của KH106, vị trí 6.` | **Bẫy 5**: mã sai dạng (không phải KH + số) → thông báo mã sai **[đúng chữ theo đề]**; mã đã có → thông báo mã trùng **[đúng chữ theo đề]**. Danh sách rỗng: node mới vừa là head vừa là tail, in vị trí 1 (**Bẫy 2**) |
| **3. Chèn khách ưu tiên** | mã code (str) rồi vị trí k (str → int), 1 ≤ k ≤ n+1 | Chèn vào vị trí k, báo đã chèn kèm mã và vị trí **[đúng chữ theo đề]** | **Kiểm tra mã trước, vị trí sau** (Bẫy 5). Mã sai dạng / trùng: thông báo như chức năng 2, không hỏi vị trí. **Bẫy 4**: k = 0, k > n+1, hoặc không phải số nguyên → thông báo vị trí sai, giới hạn in là n+1 theo số khách hiện tại. **Bẫy 1**: k = n+1 cập nhật tail. **Bẫy 2**: k = 1 đổi head; danh sách rỗng thì node mới là cả head lẫn tail |
| **4. Hủy suất theo vị trí** | vị trí k (str → int), 1 ≤ k ≤ n | Hủy khách ở vị trí k, báo mã bị hủy **[đúng chữ theo đề]** | **Bẫy 5**: danh sách trống → thông báo danh sách trống **[đúng chữ theo đề]** (kiểm tra trước khi hỏi vị trí). **Bẫy 4**: k = 0, k > n, không phải số nguyên → thông báo vị trí sai, giới hạn in là n. **Bẫy 1**: hủy k = n cập nhật tail. **Bẫy 2**: hủy k = 1 đổi head; hủy node duy nhất thì head = tail = None |
| **5. Thoát** | "5" | Kết thúc vòng lặp, chương trình thoát bình thường | – |

Phân tách trách nhiệm: các phương thức của PreorderList chỉ nhận/trả dữ liệu (trả True/False, mã khách, hoặc None, hoặc ném lỗi riêng), **không** gọi input(), print(). Mọi input(), print(), ép kiểu int và thông báo nằm trong main.py`.

---

## 2. Luồng chương trình

### Vòng lặp chính (main.py)

```
dsach = make_list()                       # KH101..KH105
lặp mãi:
    in menu chính
    lc = input("Chọn chức năng (1-5): ").strip()
    nếu lc == "1": xem_danh_sach()
    nếu lc == "2": dat_coc()
    nếu lc == "3": chen_uu_tien()
    nếu lc == "4": huy_suat()
    nếu lc == "5": thoát vòng lặp
    ngược lại:    in "Lựa chọn không hợp lệ."
    (mỗi lượt xong in dòng trống rồi in lại menu chính)
```
Mọi thao tác dùng try/except quanh phần ép kiểu để không bao giờ dừng vì lỗi.

### Chức năng 1: Xem danh sách
```
in "1. Toàn bộ  2. Một trang 3 khách"
cach = input("Chọn cách xem: ")
nếu cach == "1": in to_text(head); in "Tổng: {n} khách"
nếu cach == "2":
    nếu n == 0: in thông báo trống; thoát
    s = input("Từ vị trí: ")
    nếu s không phải số nguyên hoặc s < 1 hoặc s > n:
        in thông báo vị trí sai (giới hạn 1..n); thoát
    với mỗi (vị trí, mã) trong page(s): in "{vị trí}. {mã}"
ngược lại: in "Lựa chọn không hợp lệ."
```

### Chức năng 2: Khách đặt cọc
```
code = input("Mã khách: ").strip().upper()
nếu sai dạng:        in thông báo mã sai; thoát
nếu code đã có:      in thông báo mã trùng; thoát
append(code)
in "Đã nhận cọc của {code}, vị trí {n}."
```

### Chức năng 3: Chèn ưu tiên (kiểm tra mã trước vị trí)
```
code = chuẩn hóa(input(...))
nếu sai dạng hoặc đã có: in thông báo; thoát
k = input(vị trí)
nếu k không phải số nguyên hoặc k < 1 hoặc k > n+1:
    in thông báo vị trí sai (giới hạn 1..n+1); thoát
insert_at(k, code); in thông báo thành công
```

### Chức năng 4: Hủy suất
```
nếu n == 0: in thông báo trống; thoát
k = input(vị trí)
nếu k không phải số nguyên hoặc k < 1 hoặc k > n:
    in thông báo vị trí sai (giới hạn 1..n); thoát
code = remove_at(k); in thông báo đã hủy code
```

### Thuật toán trong PreorderList (không dùng list Python để lưu)

```
append(code):                      # O(1) nhờ tail
    node = Node(code)
    nếu head là None: head = tail = node
    ngược lại: tail.next = node; tail = node
    n += 1

insert_at(k, code):                # 1 <= k <= n+1
    node = Node(code)
    nếu k == 1:                    # đầu / danh sách rỗng
        node.next = head; head = node
        nếu tail là None: tail = node
    ngược lại:
        prev = node thứ k-1        # đi k-2 bước next từ head
        node.next = prev.next
        prev.next = node
        nếu node.next là None: tail = node      # k == n+1
    n += 1

remove_at(k):                      # 1 <= k <= n
    nếu k == 1:
        bo = head; head = head.next
        nếu head là None: tail = None           # xóa node duy nhất
    ngược lại:
        prev = node thứ k-1
        bo = prev.next
        prev.next = bo.next
        nếu bo là tail: tail = prev             # k == n
    n -= 1; trả về bo.data

get(k):   đi k-1 bước next từ head, trả node thứ k
page(s):  đi tới node thứ s, lấy tối đa 3 node (dừng khi hết), trả [(vị trí, mã), ...]
```

---

## 3. Sơ đồ con trỏ khi chèn, hủy

Danh sách mẫu: KH101 -> KH102 -> KH103 -> KH104 -> KH105, head = KH101, tail = KH105. X là node mới.

### 3.1 Chèn vào vị trí 1 (đầu)
```
Trước:  head -> [101] -> [102] -> ... -> [105] <- tail

Bước 1: X.next = head            X -> [101]
Bước 2: head = X

Sau:    head -> [X] -> [101] -> [102] -> ... -> [105] <- tail
```
- Node đổi next: chỉ **X** (node cũ không đổi).
- **head đổi**, tail không đổi. Nếu danh sách rỗng: head = tail = X.

### 3.2 Chèn vào giữa, ví dụ vị trí 3
```
Trước:  [101] -> [102] -> [103] -> [104] -> [105]
                   ^prev (node k-1 = 2)

Bước 1: X.next = prev.next        X -> [103]
Bước 2: prev.next = X             [102] -> X

Sau:    [101] -> [102] -> [X] -> [103] -> [104] -> [105]
```
- Node đổi next: **X** và **node k-1 (KH102)**.
- head, tail đều **không đổi**.

### 3.3 Chèn vào vị trí n+1 (cuối), n = 5, k = 6
```
Trước:  [101] -> ... -> [105] -> None      tail = [105]

Bước 1: X.next = None   (= tail.next cũ)
Bước 2: [105].next = X
Bước 3: tail = X

Sau:    [101] -> ... -> [105] -> [X] -> None      tail = [X]
```
- Node đổi next: **X** và **node cũ ở cuối (KH105)**.
- **tail đổi**, head không đổi (trừ khi danh sách rỗng).

### 3.4 Hủy vị trí n (cuối), n = 5, k = 5
```
Trước:  [101] -> [102] -> [103] -> [104] -> [105] -> None
                                     ^prev (k-1 = 4)      tail = [105]

Bước 1: prev.next = bo.next   [104].next = None
Bước 2: tail = prev           tail = [104]

Sau:    [101] -> [102] -> [103] -> [104] -> None          tail = [104]
```
- Node đổi next: **node k-1 (KH104)**.
- **tail đổi** (lùi về node k-1), head không đổi. Singly linked không có con trỏ ngược nên **bắt buộc duyệt từ head** để tìm prev; không dùng tail để tự lùi được.

### 3.5 Hủy vị trí 1 (đầu) và node duy nhất
```
Hủy vị trí 1:       head = head.next          (head đổi; tail không đổi)
Hủy node duy nhất:  head = None, tail = None  (cả hai đổi)
```

### Tổng hợp khi nào đổi head, tail

| Thao tác | Node đổi next | head đổi? | tail đổi? |
|---|---|---|---|
| Chèn k = 1 | node mới | **Có** | Chỉ khi danh sách rỗng |
| Chèn 1 < k ≤ n | node mới + node k-1 | Không | Không |
| Chèn k = n+1 | node mới + tail cũ | Không (trừ rỗng) | **Có** |
| Hủy k = 1 | không có (chỉ dời head) | **Có** | Chỉ khi n = 1 |
| Hủy 1 < k < n | node k-1 | Không | Không |
| Hủy k = n (n ≥ 2) | node k-1 | Không | **Có** |

---

## 4. Số node đi qua và Big-O

"Số node đi qua" tính là số node phải **đọc** (đứng lên) từ head cho tới khi làm xong bước tìm vị trí; vị trí k, danh sách có n node.

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| get(k) | k node (đi k-1 bước next) | O(k) ⊆ **O(n)** |
| insert_at(k)| k = 1: **0**; 1 < k ≤ n: **k-1** (đến node k-1); k = n+1: **0** nhờ tail (nếu không dùng tail sẽ là n) | tốt nhất O(1) (đầu, cuối); tổng quát **O(k) ⊆ O(n)** |
| remove_at(k) | k = 1: **0**; 1 < k ≤ n: **k-1** (đến node k-1); k = n: **n-1** (vẫn phải duyệt để tìm node n-1) | tốt nhất O(1) (k = 1); xấu nhất **O(n)** (k = n) |
| page(s) | s node để tới vị trí s, rồi thêm tối đa 3 node: tối đa s + 2 node (trang cuối ít hơn) | O(s + 3) = **O(n)** |
| append (thêm cuối) | 0 nhờ tail | **O(1)** |

Ví dụ n = 5: chèn k = 3 đi qua 2 node; hủy k = 5 đi qua 4 node; page(4) đi qua 4 node rồi lấy 2 khách (4, 5).

Phần "nối con trỏ" của insert_at, remove_at luôn là **O(1)**; chi phí O(n) chỉ nằm ở việc **tìm** node k-1.

---

## 5. So với list Python

Xét danh sách n khách, thao tác chèn ở vị trí 1 (khách ưu tiên lên đầu).

| | Danh sách liên kết đơn (có head, tail) | list Python (lst.insert(0, x)) |
|---|---|---|
| Phải làm gì | Tạo 1 node, x.next = head, head = x | Dời **toàn bộ n phần tử** sang phải 1 ô trong mảng, rồi gán ô 0 |
| Số phần tử bị chạm | **0** node cũ bị chạm (chỉ đọc head) | **n** phần tử bị dời |
| Chi phí | **O(1)** | **O(n)** |

So sánh đầy đủ:

| Thao tác | Liên kết đơn | `list` Python |
|---|---|---|
| Chèn vị trí 1 | O(1) | O(n) (dời n phần tử) |
| Chèn giữa vị trí k | O(k) tìm + O(1) nối | O(1) tìm + O(n-k) dời |
| Chèn cuối | O(1) nhờ `tail` | O(1) phân bổ (`append`) |
| Hủy vị trí 1 | O(1) | O(n) (`pop(0)` dời n-1 phần tử) |
| Hủy vị trí cuối | **O(n)** (phải tìm node n-1) | O(1) (`pop()`) |
| Truy cập vị trí k | O(k) | O(1) |
| Bộ nhớ | thêm 1 con trỏ `next` mỗi node, node rải rác | mảng liền kề, ít chi phí phụ |

