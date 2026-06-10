import logging

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Completed"
    }
]

for match in matches:
    if match['score_a'] == 0 and match['score_b'] == 0:
        match['status'] = 'Pending'

logging.basicConfig(
    filename='tournament_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s'
)

logging.basicConfig(
    filename='tournament_app.log',
    level=logging.WARNING,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s'
)

logging.basicConfig(
    filename='tournament_app.log',
    level=logging.ERROR,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s'
)

def find_match_by_id(input_id):
    for index, match in enumerate(matches):
        if match['match_id'] == input_id:
            return index
    return -1

def determine_winner(match):
    if match['score_a'] > match['score_b']:
        return match['team_a']
    elif match['score_a'] < match['score_b']:
        return match['team_b']
    elif match['status'] == 'Completed':
        return 'Draw'
    else:
        return 'Not Started'

def display_matches(match_list):
    print('--- LỊCH THI ĐẤU & KẾT QUẢ ---')
    print('Mã trận   | Đội A           | Đội B           | Tỷ số   | Trạng thái')
    print('----------------------------------------------------------------------')
    for match in match_list:
        print('{match_id:<9} | {team_a:<15} | {team_b:<15} | {score_a}-{score_b:<5} | {status}'.format_map(match))

def add_match():
    print('--- THÊM TRẬN ĐẤU MỚI ---')

    new_id = input('Nhập mã trận đấu: ').strip().upper()
    if find_match_by_id(new_id) != -1:
        print('Lỗi: Mã trận đấu M01 đã tồn tại')
        logging.warning(f'Match ID {new_id} already exists')
        return
    elif new_id == '':
        print('Mã trận đấu không được để trống')
        logging.warning('User tried to add a match with empty match ID')
        return
    
    new_team_a = input('Nhập tên Đội A: ').strip().title()
    if new_team_a == '':
        print('Tên đội không được để trống')
        logging.warning('User tried to add a match with empty team name')
        return
    
    new_team_b = input('Nhập tên Đội B: ').strip().title()
    if new_team_b == '':
        print('Tên đội không được để trống')
        logging.warning('User tried to add a match with empty team name')
        return
    
    matches.append({
        "match_id": new_id,
        "team_a":new_team_a,
        "team_b": new_team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    })
    print('Thành công: Đã thêm trận đấu M03')
    logging.info(f'Match {new_id} added successfully')

def update_score(match_list):
    print('--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---')

    find_id = input('Nhập mã trận đấu cần cập nhật: ').strip().upper()
    match_index = find_match_by_id(find_id)
    if match_index == -1:
        print(f'Không tìm thấy trận đấu mang mã {find_id}')
        logging.warning(f'Match ID {find_id} already exists')
        return
    elif find_id == '':
        print('Mã trận đấu không được để trống')
        logging.warning(f'User tried to update non-existing match {find_id}')
        return
    
    while True:
        new_score_a = input('Nhập điểm Đội A: ').strip()
        try:
            new_score_a = int(new_score_a)
            if new_score_a < 0:
                print('Điểm số phải lớn hơn hoặc bằng 0')
                logging.error(f'Negative score input detected: {new_score_a}')
                continue
            break
        except:
            print('Điểm số phải là số nguyên. Vui lòng nhập lại')
            logging.error(f"Invalid score input. Error: invalid literal for int() with base 10: '{new_score_a}'")
    
    while True:
        new_score_b = input('Nhập điểm Đội B: ').strip()
        try:
            new_score_b = int(new_score_b)
            if new_score_b < 0:
                print('Điểm số phải lớn hơn hoặc bằng 0')
                logging.error(f'Negative score input detected: {new_score_b}')
                continue
            break
        except:
            print('Điểm số phải là số nguyên. Vui lòng nhập lại')
            logging.error(f"Invalid score input. Error: invalid literal for int() with base 10: '{new_score_b}'")

    if new_score_a == 0 and new_score_b == 0:
        confirm = input('Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ').strip().lower()
        if confirm == 'n':
            print(f'Thành công: Đã hủy cập nhật tỷ số trận đấu {find_id}')
            logging.info(f'Match {find_id} score updated failed')
            return
    
    match_list[match_index]['status'] = 'Completed'
    match_list[match_index]['score_a'] = new_score_a
    match_list[match_index]['score_b'] = new_score_b

    print(f'Thành công: Đã cập nhật tỷ số trận đấu {find_id}')
    logging.info(f'Match {find_id} score updated successfully')

def generate_report(match_list):
    total_completed = 0
    check_completed = False
    print('--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---')

    for match in match_list:
        if match['satus'] == 'Completed':
            check_completed = True
            break
    
    if check_completed:
        for match in match_list:
            print(f'{match['match_id']}: {'{team_a} {score_a}-{score_b} {team_b}'.format_map(match):<13} | Kết quả: {determine_winner(match)}')
            if match['status'] == 'Completed':
                total_completed += 1
    
    else:
        print('Chưa có trận đấu nào hoàn thành')
    
    print(f'Tổng số trận đã hoàn thành: {total_completed}')
    logging.info('User generated tournament report')

def main():
    while True:
        choice = input('''\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====
1. Hiển thị lịch thi đấu & Kết quả
2. Thêm trận đấu mới
3. Cập nhật tỷ số trận đấu
4. Báo cáo thống kê
5. Thoát chương trình
================================================== 
Chọn chức năng (1-5): ''')
        print('')
        match choice:
            case '1':
                if matches:
                    display_matches(matches)
                    logging.info('User viewed the match list')
                else:
                    print('Hiện chưa có trận đấu nào trong hệ thống.')
            case '2':
                add_match()
            case '3':
                if matches:
                    update_score(matches)
                else:
                    print('Hiện chưa có trận đấu nào trong hệ thống.')
            case '4':
                if matches:
                    generate_report(matches)
                else:
                    print('Hiện chưa có trận đấu nào trong hệ thống.')
            case '5':
                print('Kết thúc chương trình')
                logging.info('User exits tournament app')
                break
            case _:
                print('Lựa chọn không hợp lệ')
                logging.warning('Invalid menu choice selected')

main()