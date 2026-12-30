# Phân tích và thiết kế: xếp vé theo lô

## 1. Input / Output

| Hàm                            | Đầu vào (kiểu dữ liệu)                                             | Trả về khi hợp lệ                                                                                        | Trả về trong các bẫy                                                                                                                                                             |
| ------------------------------- | ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| split_batches(items, size)  | items: list tuple (mã vé, giá); size: số nguyên dương | Danh sách các lô, lô cuối có thể ít phần tử hơn. Mỗi lô được sorted riêng theo x[1] | Khi items=[] trả []. Với size<=0 hoặc size không phải int, hàm không chia được; hàm công khai này gọi hợp lệ sau kiểm tra của sort_tickets |
| merge_batches(batches)      | Danh sách các lô đã xếp theo giá                                  | (list_đã_trộn, số_lần_gọi_merge_by, số_vòng)                                                     | batches=[] -> ([], 0, 0); một lô -> chính lô đó, 0 lần trộn, 0 vòng                                                                                                 |
| sort_tickets(tickets, size) | tickets: list vé; size: kích thước lô                       | (list vé tăng theo giá, dòng báo cáo)                                                              | size=0, âm hoặc số thực -> chuỗi lỗi. tickets=[], size hợp lệ -> ([], "Số lô: 0 \| Lần trộn: 0 \| Vòng trộn: 0")                                         |

## 2. Giải thuật merge_batches, số lần trộn, số vòng

1. Sao chép từng lô thành list độc lập để không sửa dữ liệu đầu vào.
2. Nếu còn hơn một lô, tăng biến đếm vòng.
3. Duyệt cur theo cặp kề nhau và gọi merge_by; mỗi kết quả đưa vào nxt.
4. Nếu số lô lẻ, chuyển riêng lô cuối sang nxt mà không trộn.
5. Gán cur=nxt và lặp lại cho tới khi còn một lô.

**Lưu đồ:** cur=[] hoặc 1 lô -> kết thúc; cur>=2 -> tăng vòng -> trộn từng cặp kề nhau -> giữ lô lẻ -> gán cur=nxt -> quay lại kiểm tra.

Mỗi vòng làm giảm số lô còn lại tối đa một nửa (hoặc hơn nếu lấy lô lẻ); vì vòng kết thúc tại 1 lô nên số vòng là ceil(log2(k)) với k là số lô. Vòng 5 lô: 5->3->2->1, 3 vòng; 9 lô: 9->5->3->2->1, 4 vòng; 40 lô: 40->20->10->5->3->2->1, 6 vòng. Mỗi lần trộn làm số lô giảm đúng 1. Có k lô thì sau k-1 lần trộn còn một lô, vì vậy lần trộn luôn bằng k-1.

## 3. Giữ thứ tự bán khi cùng giá

sorted trong Python ổn định: trong một lô, vé cùng giá được giữ theo thứ tự ban đầu. merge_by dùng <= ở điều kiện bên trái, nên hai vé cùng giá ở hai lô khác nhau cũng lấy vé của lô đứng trước trước. Vì các lô được chia theo thứ tự bán liên tiếp và các phép trộn luôn ghép cặp kề nhau theo thứ tự này, thứ tự bán toàn cục được giữ.

Nếu "trộn lô 1 với lô 3 trước", thuật toán làm sai thứ tự ghép kề: lô 2 có thể đứng trước lô 3 trong dữ liệu gốc nhưng lại chưa được trộn với lô 1. Khi gặp vé cùng giá, merge_by chỉ biết thứ tự trong hai lô được truyền vào, không biết vị trí bán của hai vé; nên kết quả có thể đảo thứ tự so với thứ tự bán. Muốn giữ ổn định phải ghép theo thứ tự lô liên tiếp.

## 4. Chạy tay lô 2 vé

| Vòng            | Các lô sau vòng                                                    |
| ---------------- | --------------------------------------------------------------------- |
| Ban đầu: 5 lô | [V02,V01], [V04,V03], [V08,V05], [V07,V09], [V06] |
| Vòng 1          | [V02,V04,V01,V03], [V07,V08,V05,V09], [V06]               |
| Vòng 2          | [V02,V04,V07,V08,V05,V01,V03,V09], [V06]                      |
| Vòng 3          | [V02,V04,V08,V07,V05,V01,V09,V03,V06]                             |

## 5. Bộ dữ liệu thử

| Đầu vào                 | Kết quả mong đợi                                                               | Kết quả chạy thật                                   |
| -------------------------- | ---------------------------------------------------------------------------------- | ------------------------------------------------------- |
| 9 vé, size=2          | 5 lô; 4 lần trộn; 3 vòng; thứ tự mã V02,V04,V08,V07,V05,V01,V09,V03,V06 | Khớp test và kịch bản                               |
| 9 vé, size=100        | 1 lô; 0 lần trộn; 0 vòng                                                       | Số lô: 1 \| Lần trộn: 0 \| Vòng trộn: 0         |
| 9 vé, size=1          | 9 lô; 8 lần trộn; 4 vòng                                                       | Số lô: 9 \| Lần trộn: 8 \| Vòng trộn: 4         |
| [], size=4         | Không có lô và không trộn                                                    | ([], "Số lô: 0 \| Lần trộn: 0 \| Vòng trộn: 0") |
| size=0,-3,2.5          | Báo kích thước sai                                                             | Kích thước lô phải là số nguyên dương     |
| 200.000 vé, size=5000 | 40 lô; 39 lần trộn; 6 vòng; đúng danh sách sorted theo giá             | 5 test đều xanh; test hiệu năng dưới 4 giây      |

## 6. Độ phức tạp

Gọi số vé là n, kích thước lô là s, số lô là k=ceil(n/s).

- Xếp từng lô: dùng sorted trên k lô. Tổng thời gian của các xếp lô là O(n log s), tốt hơn khi các lô đã gần xếp vì Timsort tận dụng run.
- Trộn: k-1 lần gọi. Dữ liệu tổng cộng được chép n phần tử tại mỗi vòng, nên thời gian trộn bằng O(n log k).
- Tổng: O(n log s + n log k), tương đương O(n log n) trong trường hợp tồi nhất.
- Bộ nhớ phụ: mỗi lô/merge_by và danh sách kết quả dùng bộ nhớ; lúc trộn cân nhắc được O(n) cho toàn bộ dữ liệu và O(s) cho kích thước tạm thời của một cặp lô. Không thay đổi list vé đầu vào.

## 7. Nghiên cứu mở rộng: Timsort và external sorting

**Run của Timsort:** một đoạn đã xếp hoặc chạy tăng/giảm trong dữ liệu. Timsort dùng run tự nhiên dài nhất, đảo run giảm thành tăng, rồi trộn run theo một ngăn xếp tạm để tránh trộn kém hiệu quả. Vì vậy dữ liệu đã xếp chạy rất nhanh; dữ liệu 40 đoạn đã xếp được nhận ra gần với nhiều run nên có thể nhanh hơn dữ liệu xáo trộn.

Số đo thực tế trong môi trường này (Python 3.13, 200.000 số, trung bình 5 lần):

| Dữ liệu 200.000 số | Thời gian sorted  |
| --------------------- | ------------------ |
| Xáo trộn            | khoảng 0.045228 s |
| Đã xếp             | khoảng 0.003635 s |
| 40 đoạn đã xếp   | khoảng 0.018869 s |

Kết luận và nguồn:

- Dữ liệu đã xếp gần O(n) thời gian nhận diện run; dữ liệu xáo trộn phải tìm nhiều run và trộn mạnh hơn.
- 40 đoạn đã xếp nối nhau nằm giữa hai trường hợp: Timsort nhận được 40 run, chi phí trộn thấp hơn trộn từng phần tử ngẫu nhiên nhưng cao hơn một run duy nhất.

**External sorting:** giống bài này ở chỗ chia dữ liệu thành các run/lô nhỏ có thể ở bộ nhớ, xếp từng phần, rồi ghép run. Giống Merge sort nhưng bài này giữ toàn bộ list trong bộ nhớ. Hệ quản trị cơ sở dữ liệu external sort thường đọc/ghi đĩa theo block, dùng heap hoặc cây run để trộn nhiều run, có thể chia file tạm thành nhiều lần trộn, quản lý bộ nhớ tối đa và tối ưu I/O. Dữ liệu bài này không cần ghi đĩa nhưng mô phỏng đúng nguyên lý.

Nguồn đã đọc:

- Python sorted/sorting how-to: https://docs.python.org/3/howto/sorting.html
- CPython Timsort, Wikipedia: https://en.wikipedia.org/wiki/Timsort
- Python/CPython source listsort.txt:
