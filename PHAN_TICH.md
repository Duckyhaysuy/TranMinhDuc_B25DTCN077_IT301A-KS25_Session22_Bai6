 1. Input / Output và xử lý lỗi

Số hiệu hợp lệ có dạng `EE` + 9 chữ số ASCII + `VN`. Đầu vào được bỏ khoảng trắng ở hai đầu và chuẩn hóa thành chữ in hoa; vì vậy chữ hoa, chữ thường được xem như nhau. Danh sách trong `Tracker.codes` luôn được xếp tăng dần và có đúng nội dung với `Tracker.code_set`.

| Chức năng | Input | Output khi thành công | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Xem kho | Không có | In từng dòng `<vị trí>. <số hiệu>`, vị trí bắt đầu từ 0; kho rỗng thì không có dòng số hiệu | Không làm thay đổi kho |
| 2. Nhận | Một số hiệu | `Đã nhận <số hiệu> ở vị trí <i>` | Sai định dạng: `Lỗi: Số hiệu phải có dạng EE, 9 chữ số, VN`; trùng (không phân biệt hoa thường): `Lỗi: Số hiệu đã có: <số hiệu>` |
| 3. Phát xong | Một số hiệu | `Đã phát <số hiệu>` | Sai định dạng báo lỗi định dạng; không có trong kho: `Lỗi: Không có số hiệu: <số hiệu>` |
| 4. Kiểm tra hàng loạt | Các số hiệu phân cách bởi khoảng trắng, dấu phẩy, hoặc cả hai | `Có <k>/<n> số hiệu trong kho`; nếu thiếu, in thêm `Không có: <các số hiệu>` | Không có token: `Lỗi: Chưa nhập số hiệu nào`; chỉ cần một token sai định dạng thì cả lượt báo lỗi định dạng và không trả kết quả từng phần |
| 5. Đo so sánh | Không có; chạy với n = 100.000, 200.000, 400.000 và 20.000 lượt tra | Bảng thời gian tìm nhị phân/set (ms) và kích thước list/set (KB) | Lỗi định dạng hay lỗi thao tác không làm dừng menu; số đo phụ thuộc máy và phiên bản Python |
| 6. Thoát | Chọn `6` | `Kho còn <n> bưu gửi. Tạm biệt!` rồi kết thúc | Lựa chọn ngoài 1–6 báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` và tiếp tục menu |

Các hàm nghiệp vụ trong `buu_gui.py` không đọc input hoặc in output; chúng trả dữ liệu hoặc phát sinh `ValueError` với nội dung quy định. `main.py` chịu trách nhiệm giao tiếp và bắt lỗi để tiếp tục vòng lặp.

 2. Luồng chương trình

1. Tạo `Tracker` từ dữ liệu mẫu. Khởi tạo chuẩn hóa, loại trùng, xếp list và dựng set cùng nội dung.
2. In menu, đọc lựa chọn rồi gọi đúng thao tác.
3. Với thao tác nhận/phát/kiểm tra hàng loạt, chuẩn hóa và kiểm tra đầu vào trước khi thay đổi kho. In lỗi theo tiền tố `Lỗi:` nếu nghiệp vụ phát sinh `ValueError`.
4. Nhận: dùng set để phát hiện trùng; tìm vị trí chèn bằng tìm kiếm nhị phân; chèn vào list và thêm vào set.
5. Phát: kiểm tra có trong set; tìm vị trí bằng tìm kiếm nhị phân; xóa ở list và set.
6. Sau mỗi thao tác khác thoát, quay lại menu. Chọn 6 thì in số bưu gửi còn lại và dừng.

 3. Giải thuật `has_list` và `deliver`

 `has_list(code)`

1. Chuẩn hóa và xác thực số hiệu.
2. Tìm `index = bisect_left(codes, code)`, là vị trí đầu tiên có giá trị không nhỏ hơn `code`.
3. Chỉ trả về đúng khi `index < len(codes)` **và** `codes[index] == code`. Nếu không kiểm tra phần tử tại vị trí đó, vị trí chèn của một số hiệu không tồn tại sẽ bị nhầm là “có”.
4. Không quét list; số phép so sánh là O(log n).

Chạy tay trên dữ liệu mẫu, có `EE100200342VN`:

- `bisect_left` thu hẹp khoảng tìm kiếm trong các vị trí 0–7 cho đến khi trả vị trí 2.
- Vị trí 2 nhỏ hơn độ dài 8 và `codes[2]` bằng số hiệu cần tìm, nên trả `True`.

Chạy tay với `EE100200600VN`, lớn hơn mọi số hiệu mẫu:

- Tìm kiếm nhị phân dịch cận trái qua các phần tử nhỏ hơn số cần tìm; kết quả là vị trí 8.
- `len(codes)` cũng bằng 8, nên điều kiện `index < len(codes)` sai. Hàm trả `False` mà không truy cập chỉ số ngoài list. Vị trí 8 cũng chính là vị trí chèn nếu nhận số hiệu này.

 `deliver(text)`

1. Chuẩn hóa và xác thực số hiệu; nếu sai định dạng, báo lỗi định dạng trước khi thay đổi kho.
2. Nếu số hiệu không nằm trong set, báo `Không có số hiệu: <số hiệu>`; cả list và set giữ nguyên.
3. Tìm vị trí trong list bằng `bisect_left`.
4. Xóa phần tử tại vị trí đó khỏi list và xóa cùng số hiệu khỏi set; trả về số hiệu đã phát.

Ví dụ phát `EE100200342VN`: set xác nhận có, tìm thấy ở vị trí 2, xóa vị trí 2 và xóa khóa khỏi set. Cả hai cấu trúc còn cùng bảy số hiệu. Nếu phát `EE100200600VN`, set không tìm thấy nên báo lỗi và không thay đổi cấu trúc nào.

 4. Số đo và Big-O

Đo bằng `timeit` và `sys.getsizeof` trên máy thực thi bài:

- Python: **3.15.2**
- Mỗi cỡ kho chạy 20.000 truy vấn trên cùng tập truy vấn cho cả hai cách; truy vấn được tạo với seed cố định.
- Kích thước là `sys.getsizeof` của riêng đối tượng list/set, không cộng bộ nhớ của các chuỗi số hiệu được tham chiếu.

| n | list nhị phân (ms) | set (ms) | list (KB) | set (KB) |
|---:|---:|---:|---:|---:|
| 100000 | 10.0 | 3.1 | 782 | 4096 |
| 200000 | 10.4 | 3.5 | 1586 | 8192 |
| 400000 | 13.7 | 3.9 | 3215 | 16384 |

Thời gian thực tế thay đổi theo CPU, tải máy và phiên bản Python; xu hướng vẫn cho thấy tra set nhanh hơn, còn list chiếm ít bộ nhớ vùng chứa hơn.

| Thao tác | List xếp sẵn | Set |
|---|---:|---:|
| Tra cứu | O(log n) | O(1) trung bình, O(n) trường hợp xấu |
| Nhận / thêm mới | O(n) do phải dịch phần tử khi chèn, tìm vị trí O(log n) | O(1) trung bình, O(n) trường hợp xấu |
| Phát / xóa | O(n) do phải dịch phần tử sau khi xóa, tìm vị trí O(log n) | O(1) trung bình, O(n) trường hợp xấu |
| In theo thứ tự | O(n), đã có thứ tự | Cần O(n log n) để xếp trước khi in |

Trong `Tracker`, `codes` chịu chi phí list và `code_set` phục vụ tra nhanh/kiểm tra trùng. Vì vậy thao tác thêm và phát vẫn tốn O(n) tổng thể do phải giữ list đã xếp.

 5. Chọn list hay set

Nên chọn list xếp sẵn dù tra chậm hơn khi ứng dụng thường xuyên cần in theo thứ tự, duyệt số hiệu liền trước/liền sau, hoặc cần danh sách ổn định để đối chiếu; list cũng có kích thước vùng chứa nhỏ hơn rõ rệt trong số đo này. Set phù hợp khi ưu tiên tra cứu và thêm/xóa nhanh, không cần thứ tự.
