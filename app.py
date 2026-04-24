from flask import Flask, request, jsonify, send_file

app = Flask(__name__)

# 🌟 新增：將帳號密碼表移至後端，讓伺服器能記住修改後的密碼
users_db = {
    'admin': {'id': 'admin', 'name': '管理員', 'role': 'admin', 'password': 'admin'},
    'math': {'id': 'math', 'name': '數學小老師', 'role': 'ta', 'password': '1234'},
    'english': {'id': 'english', 'name': '英文小老師', 'role': 'ta', 'password': '1234'},
    'chinese': {'id': 'chinese', 'name': '國文小老師', 'role': 'ta', 'password': '1234'},
    'physics': {'id': 'physics', 'name': '物理小老師', 'role': 'ta', 'password': '1234'},
    'chemistry': {'id': 'chemistry', 'name': '化學小老師', 'role': 'ta', 'password': '1234'},
    'geography': {'id': 'geography', 'name': '地理小老師', 'role': 'ta', 'password': '1234'},
    'history': {'id': 'history', 'name': '歷史小老師', 'role': 'ta', 'password': '1234'},
    'civics': {'id': 'civics', 'name': '公民小老師', 'role': 'ta', 'password': '1234'},
    'biology': {'id': 'biology', 'name': '生物小老師', 'role': 'ta', 'password': '1234'}
}

# 模擬後端資料庫：儲存時段狀態
slots_db = {
    'thu1': {'id': 'thu1', 'name': '週四 第 1 時段', 'bookedBy': None, 'bookedByName': None},
    'thu2': {'id': 'thu2', 'name': '週四 第 2 時段', 'bookedBy': None, 'bookedByName': None},
    'fri1': {'id': 'fri1', 'name': '週五 第 1 時段', 'bookedBy': None, 'bookedByName': None},
    'fri2': {'id': 'fri2', 'name': '週五 第 2 時段', 'bookedBy': None, 'bookedByName': None}
}

@app.route('/')
def index():
    return send_file('index.html')

# 🌟 新增 API：處理登入驗證
@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    user_id = data.get('user_id')
    password = data.get('password')

    user = users_db.get(user_id)
    if user and user['password'] == password:
        # 登入成功，回傳不包含密碼的使用者資訊
        safe_user = { 'id': user['id'], 'name': user['name'], 'role': user['role'] }
        return jsonify({'success': True, 'user': safe_user})
    return jsonify({'success': False, 'message': '帳號或密碼錯誤'})

# 🌟 新增 API：處理修改密碼
@app.route('/api/change_password', methods=['POST'])
def change_password():
    data = request.json
    user_id = data.get('user_id')
    old_password = data.get('old_password')
    new_password = data.get('new_password')

    user = users_db.get(user_id)
    if not user or user['password'] != old_password:
        return jsonify({'success': False, 'message': '舊密碼輸入錯誤！'})
    
    # 更新為新密碼
    user['password'] = new_password
    return jsonify({'success': True, 'message': '密碼修改成功！下次請使用新密碼登入。'})

@app.route('/api/slots', methods=['GET'])
def get_slots():
    return jsonify(list(slots_db.values()))

@app.route('/api/book', methods=['POST'])
def book_slot():
    data = request.json
    slot_id = data.get('slot_id')
    
    if slots_db[slot_id]['bookedBy'] is None:
        slots_db[slot_id]['bookedBy'] = data.get('user_id')
        slots_db[slot_id]['bookedByName'] = data.get('user_name')
        return jsonify({'success': True})
    return jsonify({'success': False}), 409

@app.route('/api/cancel', methods=['POST'])
def cancel_slot():
    data = request.json
    slot_id = data.get('slot_id')
    
    if slots_db[slot_id]['bookedBy'] == data.get('user_id'):
        slots_db[slot_id]['bookedBy'] = None
        slots_db[slot_id]['bookedByName'] = None
        return jsonify({'success': True})
    return jsonify({'success': False}), 403

@app.route('/api/reset', methods=['POST'])
def reset_slots():
    for key in slots_db:
        slots_db[key]['bookedBy'] = None
        slots_db[key]['bookedByName'] = None
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)