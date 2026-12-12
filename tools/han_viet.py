"""Âm Hán Việt của chữ Hán, để ghi cột "Hán Việt" cho từ vựng
(giống cách trình bày của sổ tay từ vựng N5: 会社員 → Hội Xã Viên)."""
import re

HV = dict(x.split(":") for x in """
私:Tư 人:Nhân 男:Nam 女:Nữ 子:Tử 友:Hữu 達:Đạt 家:Gia 族:Tộc 父:Phụ 母:Mẫu
兄:Huynh 姉:Tỷ 弟:Đệ 妹:Muội 主:Chủ 内:Nội 名:Danh 前:Tiền 国:Quốc 皆:Giai
先:Tiên 生:Sinh 学:Học 会:Hội 社:Xã 員:Viên 医:Y 者:Giả 仕:Sĩ 事:Sự 議:Nghị
校:Hiệu 大:Đại 授:Thụ 業:Nghiệp 宿:Túc 題:Đề 試:Thí 験:Nghiệm 質:Chất 問:Vấn
言:Ngôn 葉:Diệp 漢:Hán 字:Tự 辞:Từ 書:Thư 本:Bản 刺:Thích 資:Tư 料:Liệu 休:Hưu
部:Bộ 屋:Ốc 駅:Dịch 銀:Ngân 行:Hành 郵:Bưu 便:Tiện 局:Cục 病:Bệnh 院:Viện 図:Đồ
館:Quán 公:Công 園:Viên 店:Điếm 食:Thực 堂:Đường 町:Đinh 道:Đạo 空:Không 港:Cảng
受:Thụ 付:Phó 務:Vụ 所:Sở 室:Thất 外:Ngoại 中:Trung 上:Thượng 下:Hạ 後:Hậu 隣:Lân
近:Cận 今:Kim 日:Nhật 明:Minh 昨:Tạc 毎:Mỗi 朝:Triều 昼:Trú 晩:Vãn 夜:Dạ 午:Ngọ
週:Chu 末:Mạt 来:Lai 年:Niên 去:Khứ 時:Thời 間:Gian 曜:Diệu 月:Nguyệt 誕:Đản
春:Xuân 夏:Hạ 冬:Đông 理:Lý 肉:Nhục 魚:Ngư 野:Dã 菜:Thái 果:Quả 物:Vật 卵:Noãn
水:Thủy 茶:Trà 牛:Ngưu 乳:Nhũ 酒:Tửu 弁:Biện 当:Đương 飲:Ẩm 砂:Sa 糖:Đường 塩:Diêm
金:Kim 財:Tài 布:Bố 円:Viên 買:Mãi 服:Phục 靴:Ngoa 傘:Tản 計:Kế 切:Thiết 手:Thủ
荷:Hà 高:Cao 安:An 全:Toàn 一:Nhất 電:Điện 車:Xa 地:Địa 鉄:Thiết 新:Tân 幹:Cán
線:Tuyến 自:Tự 転:Chuyển 飛:Phi 機:Cơ 符:Phù 旅:Lữ 出:Xuất 張:Trương 右:Hữu 左:Tả
信:Tín 号:Hiệu 机:Cơ 椅:Ỷ 窓:Song 気:Khí 鍵:Kiện 話:Thoại 冷:Lãnh 蔵:Tàng 庫:Khố
写:Tả 真:Chân 紙:Chỉ 聞:Văn 箱:Tương 体:Thể 頭:Đầu 目:Mục 耳:Nhĩ 口:Khẩu 足:Túc
歯:Xỉ 風:Phong 邪:Tà 熱:Nhiệt 薬:Dược 元:Nguyên 天:Thiên 雨:Vũ 雪:Tuyết 山:Sơn
川:Xuyên 海:Hải 花:Hoa 犬:Khuyển 猫:Miêu 暑:Thử 寒:Hàn 暖:Noãn 涼:Lương 小:Tiểu
古:Cổ 悪:Ác 難:Nan 易:Dị 忙:Mang 楽:Lạc 遠:Viễn 早:Tảo 長:Trường 短:Đoản 多:Đa
少:Thiểu 痛:Thống 静:Tĩnh 有:Hữu 親:Thân 利:Lợi 暇:Hạ 丈:Trượng 夫:Phu 好:Hảo
嫌:Hiềm 簡:Giản 単:Đơn 帰:Quy 起:Khởi 寝:Tẩm 見:Kiến 読:Độc 待:Đãi 働:Động
勉:Miễn 強:Cường 分:Phân 使:Sử 作:Tác 送:Tống 入:Nhập 乗:Thừa 降:Giáng 始:Thủy
終:Chung 教:Giáo 習:Tập 借:Tá 貸:Thải 持:Trì 忘:Vong 覚:Giác 知:Tri 住:Trú 遊:Du
泳:Vịnh 歩:Bộ 開:Khai 閉:Bế 消:Tiêu 撮:Toát 洗:Tẩy 呼:Hô 急:Cấp 失:Thất 礼:Lễ
願:Nguyện 疲:Bì 何:Hà 然:Nhiên 緒:Tự 診:Chẩn 探:Thám 遅:Trì 拾:Thập 連:Liên
絡:Lạc 直:Trực 接:Tiếp 平:Bình 捨:Xá 燃:Nhiên 申:Thân 込:Nhập 片:Phiến 付:Phó
調:Điều 故:Cố 合:Hợp 場:Trường 度:Độ 盆:Bồn 缶:Phẫu 置:Trí 踊:Dũng 障:Chướng 届:Giới 番:Phiên 号:Hiệu 運:Vận 動:Động 会:Hội
歌:Ca 伝:Truyền 吸:Hấp 払:Phất 思:Tư 立:Lập 取:Thủ 座:Tọa 曲:Khúc 頑:Ngoan 登:Đăng 走:Tẩu 要:Yếu 頼:Lại 死:Tử 着:Trước 咲:Tiếu 脱:Thoát 返:Phản 押:Áp 勤:Cần 止:Chỉ 答:Đáp 考:Khảo 浴:Dục 結:Kết 婚:Hôn 散:Tán 練:Luyện 掃:Tảo 除:Trừ 濯:Trạc
不:Bất 両:Lưỡng 乾:Can 予:Dự 争:Tranh 交:Giao 他:Tha 件:Kiện 位:Vị 修:Tu 倒:Đảo 候:Hậu 値:Trị 健:Kiện 偶:Ngẫu 傾:Khuynh
僚:Liêu 優:Ưu 光:Quang 免:Miễn 具:Cụ 凍:Đống 別:Biệt 到:Đáo 割:Cát 加:Gia 効:Hiệu 募:Mộ 勧:Khuyến 包:Bao 化:Hóa 卒:Tốt
危:Nguy 厳:Nghiêm 収:Thu 司:Ti 同:Đồng 吐:Thổ 告:Cáo 味:Vị 和:Hòa 咳:Khái 品:Phẩm 喜:Hỷ 在:Tại 報:Báo 境:Cảnh 増:Tăng
売:Mại 変:Biến 太:Thái 奨:Tưởng 婦:Phụ 季:Quý 守:Thủ 定:Định 実:Thực 寂:Tịch 察:Sát 専:Chuyên 就:Tựu 島:Đảo 嵐:Lam 差:Sai
干:Can 康:Khang 引:Dẫn 影:Ảnh 往:Vãng 律:Luật 徐:Từ 従:Tùng 得:Đắc 復:Phục 心:Tâm 必:Tất 応:Ứng 怖:Bố 性:Tính 怪:Quái
恥:Sỉ 悔:Hối 悩:Não 情:Tình 意:Ý 感:Cảm 態:Thái 慌:Hoảng 慢:Mạn 慣:Quán 懐:Hoài 成:Thành 我:Ngã 戚:Thích 戦:Chiến 抱:Bão
担:Đảm 挙:Cử 揃:Tiễn 提:Đề 換:Hoán 損:Tổn 支:Chi 政:Chính 敵:Địch 文:Văn 断:Đoạn 星:Tinh 景:Cảnh 晴:Tình 暗:Ám 曇:Đàm
替:Thế 枯:Khô 査:Tra 栄:Vinh 格:Cách 森:Sâm 横:Hoành 次:Thứ 正:Chính 残:Tàn 段:Đoạn 比:Tỷ 汚:Ô 決:Quyết 沈:Trầm 沢:Trạch
治:Trị 法:Pháp 波:Ba 注:Chú 津:Tân 活:Hoạt 派:Phái 混:Hỗn 済:Tế 渋:Sáp 減:Giảm 温:Ôn 湿:Thấp 満:Mãn 溶:Dung 滞:Trệ
激:Kích 点:Điểm 無:Vô 特:Đặc 犯:Phạm 状:Trạng 現:Hiện 環:Hoàn 用:Dụng 画:Họa 留:Lưu 畳:Điệp 疑:Nghi 症:Chứng 痩:Sấu 発:Phát
相:Tương 眠:Miên 眺:Thiếu 睡:Thụy 確:Xác 祝:Chúc 税:Thuế 稼:Giá 第:Đệ 等:Đẳng 節:Tiết 約:Ước 純:Thuần 素:Tố 細:Tế 組:Tổ
経:Kinh 給:Cấp 続:Tục 緊:Khẩn 締:Đế 緩:Hoãn 績:Tích 羨:Tiện 義:Nghĩa 職:Chức 肩:Kiên 育:Dục 興:Hứng 色:Sắc 落:Lạc 蒸:Chưng
術:Thuật 表:Biểu 複:Phức 観:Quan 解:Giải 記:Ký 許:Hứa 訴:Tố 詳:Tường 誘:Dụ 説:Thuyết 課:Khóa 談:Đàm 講:Giảng 謝:Tạ 警:Cảnh
貯:Trữ 費:Phí 賃:Nhẫm 賢:Hiền 贅:Chuế 越:Việt 身:Thân 輩:Bối 述:Thuật 迷:Mê 追:Truy 退:Thoái 通:Thông 進:Tiến 過:Quá 適:Thích
選:Tuyển 配:Phối 重:Trọng 釣:Điếu 鋭:Nhuệ 門:Môn 険:Hiểm 際:Tế 隠:Ẩn 雑:Tạp 雷:Lôi 震:Chấn 面:Diện 響:Hưởng 預:Dự 領:Lĩnh
類:Loại 養:Dưỡng 駐:Trú 驚:Kinh 骨:Cốt 齢:Linh
世:Thế 乏:Phạp 介:Giới 仮:Giả 任:Nhiệm 企:Xí 供:Cung 価:Giá 保:Bảo 備:Bị 傷:Thương
兼:Kiêm 再:Tái 制:Chế 刻:Khắc 則:Tắc 削:Tước 副:Phó 力:Lực 劣:Liệt 努:Nỗ 労:Lao 占:Chiếm
参:Tham 及:Cập 反:Phản 向:Hướng 含:Hàm 命:Mệnh 商:Thương 善:Thiện 営:Doanh 噴:Phún 回:Hồi
固:Cố 圧:Áp 域:Vực 奇:Kỳ 契:Khế 存:Tồn 孤:Cô 宇:Vũ 宙:Trụ 客:Khách 害:Hại 寛:Khoan 対:Đối
寿:Thọ 導:Đạo 層:Tầng 市:Thị 師:Sư 府:Phủ 念:Niệm 怠:Đãi 恵:Huệ 悟:Ngộ 患:Hoạn 慎:Thận
慮:Lự 憧:Sung 才:Tài 打:Đả 扱:Tráp 承:Thừa 技:Kỹ 投:Đầu 招:Chiêu 拠:Cứ 振:Chấn 排:Bài
援:Viện 携:Huề 操:Thao 改:Cải 整:Chỉnh 昇:Thăng 昧:Muội 普:Phổ 曖:Ái 望:Vọng 材:Tài 析:Tích
林:Lâm 染:Nhiễm 柔:Nhu 株:Chu 根:Căn 案:Án 検:Kiểm 極:Cực 概:Khái 標:Tiêu 権:Quyền 欲:Dục
民:Dân 求:Cầu 油:Du 況:Huống 洪:Hồng 深:Thâm 渉:Thiệp 源:Nguyên 滅:Diệt 滑:Hoạt 漠:Mạc
火:Hỏa 災:Tai 為:Vi 独:Độc 率:Suất 産:Sản 略:Lược 異:Dị 療:Liệu 的:Đích 皮:Bì 益:Ích
省:Tỉnh 看:Khán 研:Nghiên 祉:Chỉ 福:Phúc 積:Tích 究:Cứu 筋:Cân 策:Sách 算:Toán 索:Sách
絶:Tuyệt 縮:Súc 能:Năng 脳:Não 膚:Phu 至:Chí 著:Trứ 虚:Hư 血:Huyết 被:Bị 装:Trang 補:Bổ
規:Quy 設:Thiết 評:Bình 詫:Sá 誇:Khoa 認:Nhận 誠:Thành 論:Luận 謙:Khiêm 識:Thức 譲:Nhượng
護:Hộ 負:Phụ 責:Trách 赤:Xích 軟:Nhuyễn 輸:Thâu 逃:Đào 避:Tị 都:Đô 鈍:Độn 防:Phòng 隔:Cách
需:Nhu 顧:Cố 騒:Tao 黒:Hắc
""".split())

_KANJI = re.compile(r"[一-鿿々]")


def han_viet(word: str) -> str:
    """Âm Hán Việt của các chữ Hán trong từ (bỏ phần furigana), "" nếu không có chữ Hán."""
    # "{何|なん}・{何|なに}": các cách viết của cùng một từ, lấy cách đầu.
    base = re.sub(r"\|[^}]*\}", "", word.split("・")[0]).replace("{", "")
    chars = _KANJI.findall(base)
    missing = [c for c in chars if c not in HV and c != "々"]
    if missing:
        raise KeyError(f"thiếu âm Hán Việt cho {''.join(missing)} trong {word}")
    out = []
    for c in chars:
        # 々 lặp lại chữ đứng trước: 徐々 → Từ Từ.
        out.append(out[-1] if c == "々" and out else HV[c])
    return " ".join(out)
