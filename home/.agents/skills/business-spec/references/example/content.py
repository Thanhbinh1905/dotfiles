"""Worked example (fictional product): UC1 of a meeting room booking spec.

Copy this file, keep the field names, replace the text. Every UC in UCS has the same keys.
"""

TAG = "Booking"  # heading prefix: "[Booking] UC1 - Đặt phòng họp"
SUBTITLE = "Đặt phòng họp trực tuyến cho nhân viên"

# (Date dd/mm/yyyy, Name without diacritics, Changes, Version). Append one row per published version.
REVISIONS = [
    ("01/03/2026", "Nguyen Van A", "Tạo mới", "1.0"),
    ("15/03/2026", "Nguyen Van A",
     "Giới hạn mỗi lần đặt tối đa 4 giờ (UC1 - BR-02); thêm nhắc lịch trước 15 phút (mục III.2); bỏ đặt phòng định kỳ", "1.1"),
]

REQ_INTRO = ("Bảng tổng quan các yêu cầu/use case được đặc tả chi tiết ở Phần II. Quy tắc chung (gồm trạng thái lịch đặt "
             "và thông báo email) áp dụng cho toàn bộ tính năng tại Phần III, yêu cầu an toàn thông tin tại Phần IV, "
             "yêu cầu phi chức năng tại Phần V.")

# (Actors, Requirement name, Description). One row per UC, same order as UCS.
REQS = [
    ("Nhân viên", "Đặt phòng họp",
     "Nhân viên chọn phòng còn trống, khung giờ và người tham dự; hệ thống giữ phòng và gửi lời mời họp"),
]

UCS = [dict(
    name="Đặt phòng họp",
    # usecase(actors, system, cases, links, rels): cases are (id, name, is_main); rels label «include» / «extend»
    ucd=([("nv", "Nhân viên")], "Hệ thống đặt phòng họp",
         [("c1", "Đặt phòng họp", True), ("c2", "Kiểm tra phòng trống", False), ("c3", "Gửi lời mời họp", False)],
         [("nv", "c1")], [("c1", "c2", "«include»"), ("c1", "c3", "«include»")]),
    spec=dict(
        desc=("Nhân viên đặt một phòng họp cho một khung giờ trong ngày làm việc. Nhân viên chọn phòng, thời gian, "
              "người tham dự và tiêu đề cuộc họp; hệ thống kiểm tra phòng còn trống, giữ phòng và gửi lời mời họp "
              "tới người tham dự (mục III.2). Use case này không áp dụng cho phòng hội trường vì phòng hội trường "
              "chỉ do Quản trị viên đặt (mục III.1)."),
        actor="Nhân viên",
        pre=["Người dùng đã đăng nhập bằng tài khoản công ty",
             "Phòng ở trạng thái Hoạt động",
             "Người dùng chưa vượt quá 3 lịch đặt đang chờ trong ngày"],
        trigger="Người dùng nhấn \"Đặt phòng\" tại trang Lịch phòng, hoặc chọn một ô trống trên lịch của phòng",
        post=["Lịch đặt ở trạng thái Đã xác nhận",
              "Khung giờ của phòng hiển thị là Đã đặt cho mọi người dùng",
              "Người tham dự nhận lời mời họp qua email",
              "Lịch sử thao tác được ghi nhận"],
        main=["Người dùng vào trang Lịch phòng, chọn ngày và nhấn \"Đặt phòng\"",
              "Hệ thống hiển thị hộp thoại \"Đặt phòng họp\" gồm danh sách phòng, thời gian bắt đầu, thời gian kết thúc, người tham dự và tiêu đề",
              "Người dùng nhập thông tin theo bảng Validation và nhấn \"Xác nhận\"",
              "Hệ thống kiểm tra thông tin, sức chứa của phòng và khung giờ còn trống",
              "Hệ thống tạo lịch đặt ở trạng thái Đã xác nhận và hiển thị lịch đặt trên Lịch phòng",
              "Hệ thống gửi lời mời họp tới người tham dự theo mục III.2",
              "Hệ thống ghi lịch sử thao tác (người đặt, thời gian, phòng, khung giờ)"],
        # step number + letter, "→" between condition and outcome
        alt=["3a. Số người tham dự lớn hơn sức chứa của phòng → hộp thoại hiển thị cảnh báo \"Số người tham dự vượt sức chứa của phòng\" (không chặn thao tác)",
             "3b. Người dùng nhấn \"Hủy bỏ\" → hệ thống đóng hộp thoại, không tạo lịch đặt, kết thúc luồng"],
        exc=["4a. Khung giờ đã có lịch đặt khác → hệ thống hiển thị thông báo \"Phòng đã được đặt trong khung giờ này\" và gợi ý tối đa 3 phòng trống cùng khung giờ",
             "4b. Thời lượng vượt quá 4 giờ hoặc ngoài giờ làm việc → nút \"Xác nhận\" bị khóa kèm thông báo theo BR-02, kết thúc luồng",
             "6a. Gửi email thất bại → lịch đặt vẫn được tạo; hệ thống thử gửi lại tối đa 3 lần và hiển thị nhãn \"Chưa gửi được lời mời\" trên lịch đặt"],
        nfr=["Kết quả kiểm tra phòng trống hiển thị trong ≤ 2 giây",
             "Hai người đặt cùng phòng cùng khung giờ chỉ một người thành công"],
    ),
    # activity(lanes, nodes, edges)
    #   nodes: id -> (lane index, row, kind, title, subtitle); kind: term | actor | sys | ext | ok | err | dec
    #   edges: (src, dst, label, mode); mode: down | side | left | back
    act=(["Nhân viên", "Hệ thống", "Email"],
         {"s": (0, 0, "term", "Bắt đầu", ""),
          "a1": (0, 1, "actor", "Nhấn Đặt phòng", "trang Lịch phòng"),
          "s1": (1, 2, "sys", "Hộp thoại Đặt phòng họp", ""),
          "a2": (0, 3, "actor", "Nhập thông tin", "nhấn Xác nhận"),
          "d1": (1, 4, "dec", "Phòng còn trống?", ""),
          "x1": (0, 4, "err", "Phòng đã được đặt", "gợi ý phòng khác"),
          "t1": (0, 5, "term", "Kết thúc", ""),
          "ok": (1, 5, "ok", "Lịch đặt Đã xác nhận", "hiện trên Lịch phòng"),
          "m1": (2, 6, "ext", "Gửi lời mời họp", "tới người tham dự"),
          "lg": (1, 7, "sys", "Ghi lịch sử thao tác", ""),
          "t2": (1, 8, "term", "Kết thúc", "")},
         [("s", "a1", "", "down"), ("a1", "s1", "", "down"), ("s1", "a2", "", "down"), ("a2", "d1", "", "down"),
          ("d1", "x1", "Không", "side"), ("x1", "t1", "", "down"), ("d1", "ok", "Có", "down"),
          ("ok", "m1", "", "down"), ("m1", "lg", "", "down"), ("lg", "t2", "", "down")]),
    # (name, caption): protos/<name>.html rendered to img/p_<name>.png. Empty list -> proto_note is printed.
    protos=[("booking_dialog", "Hộp thoại Đặt phòng họp trên trang Lịch phòng")],
    proto_note="",
    # each BR: "text" | ("text", [bullets]) | ("text", [bullets], [blocks]); numbered BR-01.. per UC
    brs=["Nhân viên chỉ đặt được phòng họp thường. Phòng hội trường chỉ do Quản trị viên đặt (mục III.1).",
         "Mỗi lịch đặt dài tối thiểu 15 phút, tối đa 4 giờ, nằm trong giờ làm việc 08:00-18:00 từ thứ Hai đến thứ Sáu.",
         ("Mỗi nhân viên có tối đa 3 lịch đặt đang chờ trong một ngày. Lịch đặt được tính là đang chờ khi:",
          ["Lịch đặt ở trạng thái Đã xác nhận.",
           "Thời gian kết thúc chưa qua."])],
    # (Thông tin, Required "X" or "", Data Type, [Chi tiết lines]). Empty list -> val_note (default sentence).
    val=[("Phòng", "X", "Dropdown", ["Danh sách phòng ở trạng thái Hoạt động"]),
         ("Thời gian bắt đầu", "X", "Date time", ["Không ở quá khứ; bước 15 phút"]),
         ("Thời gian kết thúc", "X", "Date time", ["Sau thời gian bắt đầu; thỏa BR-02"]),
         ("Người tham dự", "", "Email", ["Tối đa 50 người; thuộc domain công ty"]),
         ("Tiêu đề", "X", "Text", ["1-100 ký tự"])],
)]

# Part III: [(title "III.N. ...", [blocks])]; block = ("p", text) | ("bullets", [text]) | ("table", header, widths, rows)
# widths are twips and sum to 8640. "**x**" in any text renders bold.
COMMON = [
    ("III.1. Loại phòng", [
        ("table", ["Loại phòng", "Sức chứa", "Người được đặt", "Ghi chú"], [2400, 1500, 2000, 2740], [
            ("Phòng họp nhỏ", "2-6 người", "Nhân viên", "Không có màn hình lớn"),
            ("Phòng họp lớn", "7-20 người", "Nhân viên", "Có màn hình và thiết bị họp trực tuyến"),
            ("Hội trường", "Trên 20 người", "Quản trị viên", "Đặt trước tối thiểu 3 ngày"),
        ]),
    ]),
    ("III.2. Thông báo email", [
        ("p", "EM-01. Hệ thống gửi lời mời họp khi lịch đặt được xác nhận, thông báo khi lịch đặt bị thay đổi hoặc hủy, và nhắc lịch trước 15 phút."),
        ("p", "EM-02. Người nhận là người đặt và danh sách người tham dự của lịch đặt."),
        ("table", ["STT", "Sự kiện", "Người nhận", "Nội dung chính"], [600, 2400, 2400, 3240], [
            ("1", "Lịch đặt được xác nhận", "Người đặt, người tham dự", "Phòng, thời gian, tiêu đề, người đặt"),
            ("2", "Nhắc lịch", "Người đặt, người tham dự", "Phòng, thời gian bắt đầu"),
        ]),
    ]),
]

# Part IV: (Mã SEC-NN, Nhóm, Yêu cầu)
SECURITY = [
    ("SEC-01", "Xác thực", "Chỉ tài khoản công ty đăng nhập được; phiên đăng nhập hết hạn sau 8 giờ không hoạt động"),
    ("SEC-02", "Phân quyền", "Nhân viên chỉ sửa, hủy được lịch đặt do chính mình tạo; Quản trị viên sửa, hủy được mọi lịch đặt"),
]

# Part V: (Nhóm, Yêu cầu)
NFR = [
    ("Hiệu năng", "Trang Lịch phòng tải trong ≤ 2 giây với 100 phòng"),
    ("Tính sẵn sàng", "Hệ thống hoạt động 99,5% thời gian trong giờ làm việc"),
]
