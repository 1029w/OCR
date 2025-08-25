from paddleocr import PaddleOCR

'''
     PP-OCRv5
'''


# 初始化 PaddleOCR 实例
ocr = PaddleOCR(
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False)

# 对示例图像执行 OCR 推理
img_url='D:\programs_code\python\PaddleOCR-main\PaddleOCR-main\docs\images\\185310636-6ce02f7c-790d-479f-b163-ea97a5a04808-20240708082238739.jpg'
#如何读取本地文件？？？？？？？？？？？
# 答：用绝对路径
result = ocr.predict(
    # input="https://paddle-model-ecology.bj.bcebos.com/paddlex/imgs/demo_image/general_ocr_002.png"
    input=img_url
)

# 可视化结果并保存 json 结果
for res in result:
    res.print()
    res.save_to_img("output2")
    res.save_to_json("output2")