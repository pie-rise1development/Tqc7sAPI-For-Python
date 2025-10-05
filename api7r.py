#flask --app ваш файл run --debug-Аутентификация(Функция)
#python -m flask --app ваш файл run-Основная функция для подключения к серверу(Работает только при глобальной установке "Flask"!)
from flask import Flask, render_template, request, jsonify #Зависимости сервера.
import requests
import json
import os
import logging
app=Flask(__name__)   
logging.basicConfig(level=logging.INFO)
logger=logging.getLogger(__name__)
@app.route("/")
def tqc1service_973(): #Функция демонстрации IP посетителя.
    if request.headers.getlist("X-Forwarded-For"):
        client_ip=request.headers.getlist("X-Forwarded-For")[0] 
    else:
        client_ip=request.remote_addr
    logger.info(f" Мистер, на форуме Tqc7sAPI был найден посетитель!!! :))) Его IP: {client_ip} 💝") #Осведомление о IP человека, который зашёл на форум. Он будет высвечиваться в консоли программы.
    r=requests.get("https://ссылка для парсинга информации.")
    json1data=json.loads(r.text)
    users=json1data['users'] #Если вам нужен парсинг чего то другого, то замените переменную "users" на нужную вам...
    save_folder="data"
    os.makedirs(save_folder, exist_ok=True)
    file_path=os.path.join(save_folder, 'users_data.json') #users_data.json-Это файл в котором сохраняется информация с форума(Файл находится в рабочей папке "data")
    with open(file_path, 'w', encoding='UTF-8') as json_file:
        json.dump(users, json_file, ensure_ascii=False, indent=4)
    return render_template('index.html', users=users) #index.html-Дизайн часть форума, без него сервер не будет работать.
@app.route("/api/users", methods=['GET'])
def give1for7accounts9api():
    try:
        r=requests.get("https://ссылка для парсинга информации.")
        r.raise_for_status()
        json1data=json.loads(r.text)
        users=json1data['users']
        save_folder="data"
        os.makedirs(save_folder, exist_ok=True)
        file_path=os.path.join(save_folder, 'users_data.json')
        with open(file_path, 'w', encoding='UTF-8') as json_file:
            json.dump(users, json_file, ensure_ascii=False, indent=4)
            return jsonify(users)
    except Exception as e:
        logger.error(f"Пожалуйста, извините! Мистер, произошла небольшая ошибка при получении данных с API: {e}")
        return jsonify({"Ошибочка: ": "Не удалось получить какие либо данные с API! Извините!!! :((("}), 500   
if __name__ == "__main__":
    app.run(debug=True)