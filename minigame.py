#import random
from random import *
luat_choi="Chọn các đáp án ABCD,"\
          "nếu đúng người chơi sẽ được phép chơi tiếp và nhận tiền thưởng cho mỗi câu hỏi,"\
          "nếu chọn sai sẽ phải chơi lại từ đầu."
cau_hoi=[]

cau_hoi.append(["World Cup 2018 được tổ chức ở nước nào?",'A.Nga','B.Brazil','C.Pháp','D.Đáp án khác',1])
cau_hoi.append(["Có một đàn vịt, cho biết 1 con đi trước thì có 2 con đi sau, 1 con đi sau thì có 2 con đi trước, 1 con đi giữa thì có 2 con đi 2 bên. Hỏi đàn vịt đó có mấy con?",'A.1','B.2','C.3','D.4',3])
cau_hoi.append(["Ở Việt Nam có 5% số người sử dụng điện thoại không có tên trong danh bạ điện thoại. Nếu ta lấy ngẫu nhiên 100 người trong danh bạ thì trung bình sẽ có bao nhiêu người không có số điện thoại.?",'A.0%','B.20%','C.50%','D.100%',1])
cau_hoi.append(["Số nào tiếp theo trong dãy: 210, 245, 320, 355, 430, 505, 540, 615?",'A.700','B.680','C.650','D.725',3])
cau_hoi.append(["Tìm số tiếp theo: 5948, 1412, 53",'A.15','B.6','C.9','D.đáp án khác',4])
cau_hoi.append(["Hai câu thơ: - Lối xưa xe ngựa hồn thu thảo. - Đền cũ lâu đài bóng tịch dương. của tác giả nào?",'A.Bà Huyện thanh Quan','B.Hồ Xuân Hương.','C.Đoàn Thị Điểm.','D.Thâm Tâm',1])
cau_hoi.append(["Quê hương của bia Heineken ở đâu?",'A.Thụy Sỹ','B.Hà lan','C.Thụy Điển','D.Ba Lan',2])
cau_hoi.append(["Khu di tích lịch sử Đền Hùng bao gồm bao nhiêu đền chính?",'A.31','B.32','C.33','D.đáp án khác',2])
cau_hoi.append(["Tìm số tiếp theo của dãy: 2, 3, 4, 6, 8, 11, 14, 18, 22, 27",'A.2','B.4','C.3','D.5',2])
cau_hoi.append(["Nguồn ngốc của ngày 1-5 bắt nguồn từ nước nào?",'A.Mỹ','B.Anh','C.Pháp','D.Đức',1])
cau_hoi.append(["Linh vật của Seagame 25 được tổ chức tại Lào là linh vật ngộ nghĩnh nào?",'A.Voi','B.Trâu','C.Gà','D.đáp án khác',1])
cau_hoi.append(["Pin được phát minh ra vào năm nào?",'A.1700','B.1750','C.1800','D.1850',3])
cau_hoi.append(["ừ nào không cùng nhóm:",'A.Đường sắt','B.Đường biên','C.Đường bộ','D.Đường thủy',2])
cau_hoi.append(["Tỉnh nào sông Hồng bắt đầu chảy vào Việt Nam?",'A.Cao Bằng','B.Lào Cai','C.Bắc Cạn','D.Thái Nguyên',2])
cau_hoi.append(["Con sông nào bắt nguồn từ Việt Nam chảy sang Trung Quốc?",'A.Sôn Hồng','B. Sông Đồng Nai','C. Sông Kỳ Cùng','D. Sông Lô',3])
cau_hoi.append(["Cây công nghiệp số 1 ở Tây Nguyên là?",'A. Chè','B. Hồ Tiêu','C. Ca Su','D. Cà Phê',4])
cau_hoi.append(["Trạng Lường là ai?",'A. Lương Thế Vinh','B. Nguyễn Bá Tĩnh','C. Nguyễn Hiền','D. Nguyễn Bỉnh Khiêm',1])
cau_hoi.append(["Triều Nguyễn có bao nhiêu vua?",'A. 10 vua','B. 11 vua','C. 12 vua','D. 13 vua',4])
cau_hoi.append(["Hố Maria (hố sâu nhất thế giới) thuộc đại dương nào?",'A.Thái Bình Dương','B.Đại Tây Dương','C.Ấn Độ Dương','D.Bắc Băng Dương',1])
cau_hoi.append(["Việt Nam đã được UNESCO công nhận bao nhiêu di sản của thế giới?",'A.5','B.6','C.7','D.8',3])
cau_hoi.append(["Sông Mê Kông chảy qua bao nhiêu quốc gia?",'A.5','B.6','C.7','D.8',2])
cau_hoi.append(["Tranh Đông Hồ là sản phẩm tranh dân gian Việt Nam của Làng Mái thuộc tỉnh nào",'A.Bắc Ninh ','B.Quảng Ninh ','C.Phú Thọ ','D.Thanh Hóa ',1])
cau_hoi.append(["Cây gì có nguồn gốc từ sa mạc Châu Phi, hiện ở nước ta chỉ có duy nhất ở Huế",'A.Hoa gạo ','B.Điệp anh đào','C.Hoa xoan ','D.Bao báp',4])
cau_hoi.append(["Tác giả của thuyết tương đối Anh-xtanh là người nước nào?",'A.ANH','B.ĐỨC','C.PHÁP','D.MỸ',2])
cau_hoi.append(["Trong các hình có cùng chu vi, hình nào có diện tích lớn nhất?",'A.Hình tròn','B.Hình vuông ','C.Hình chữ nhật','D.Hình thoi',1])
cau_hoi.append(["Nơi tổ chức lễ hội chợ Viềng",'A.Hà Nam ','B.Ninh Bình ','C.Nam Định','D.đáp án khác',3])

'''
Làm theo cú pháp để thêm câu hỏi
cau_hoi.append(["<Câu hỏi>",'A.<Đáp án>','B.<Đáp án>','C.<Đáp án>','D.<Đáp án>',<Đáp án đúng là đáp án thứ mấy từ 1-4>])

'''
