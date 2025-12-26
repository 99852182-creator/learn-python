def respond(msg):
    if msg == "你好":
        print("你好，人类")
    elif msg == "1":
        print("你选择了选项1")
    else:
        print("未知输入")

msg = input("请输入一句话：")
respond(msg)
