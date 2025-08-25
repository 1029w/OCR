file_path='D:\programs_code\python\PaddleOCR-main\PaddleOCR-main\TEST\images\img1.jpg'
with open(file_path,'rb') as f:
    with open('copy.jpg','wb') as f2:
        f2.write(f.read())