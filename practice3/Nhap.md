1. đọc đề: đề yêu cầu gì
- Điều khiển một robot giao hàng trên lưới có địa hình, đi từ kho tới (các) điểm giao hàng sao cho tốt nhất, bằng cách cài đặt và so sánh các thuật toán tìm kiếm Heuristic.

a. Input: Một lưới RxC gồm các ký hiệu địa hình, có kho S, các điểm giao G/1..k. tường #...

b. Output:
PATH: (r0, c0), (r1, c1), ... (rk, ck) : đường đi
COST: <int> chi phí
STEPS: <int> số bước đã đi
EXPANDED: <int> số nút đã mở rộng
ORDER: (r, c) (r, c) ... nút đã thăm/đi qua

2. Phân tích: mô ình hóa thành bài toán tìm kiếm: 5 thành phần

Thành phần                    Đơn điểm giao                                Đa điểm giao
=============================+============================================+==============
Trạng thái                  Ô robot đang đứng (r, c)                        Cặp (ô đang đứng, tập gói đã giao)
Trạng thái đầu              Ô S                                             (S, [])
Hành động                   Đi 4 hướng (U/D/L/R)                            Đi 4 hướng (U/D/L/R)
Chuyển trạng thái           sang ô kề nếu ô kề không phải là tường          Sang ô kề nếu ô đó là điểm giao thì 
                                                                            thêm vào tập đã giao
Kiểm tra đích               G                                               Đã giao hết mọi điểm giao (giao hết mọi gói)
Chi phí                     1 cho mỗi bước / địa hình khi vào               tổng nhiên liệu
                            (nhiên liệu)

solver: giao tiếp
|
search / optimize
|
gridworld: mô tả bản đồ

hàm manhattan:
Là heuristic h(n) trong Gready/A*: ước lượng chi phí còn lại tới đích

Cách tính: a và b là 2 ô dạng (hàng, cột)

Manhattan = tổng chênh lệch tuyệt đối của hàng và cột
Manhattan(a,b) = | a_hàng - b_hàng | + |a_cột - b_cột|
a[0], b[0] = hàng
a[1], b[1] = cột

ô hiện tại      Tính
(0,0)->(0,4)    |0-0| + |0-4|=4
(2,0)->(0,4)    |2-0| + |0-4|=6
