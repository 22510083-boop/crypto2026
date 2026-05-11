import cv2
import numpy as np
import os

def text_to_bits(text):
    bits = bin(int.from_bytes(text.encode('utf-8'), 'big'))[2:].zfill(len(text.encode('utf-8')) * 8)
    return bits

def bits_to_text(bits):
    n = int(bits, 2)
    return n.to_bytes((n.bit_length() + 7) // 8, 'big').decode('utf-8')

folder = os.path.dirname(__file__)
input_path = os.path.join(folder, 'original.png')
output_path = os.path.join(folder, 'encoded_image.png')

img = cv2.imread(input_path)

if img is not None:
    secret_text = "الطالبة: مريم خليل الزماهرة | الطالب: حسني النواجعة | تخصص: أمن سيبراني | الكلية الذكية للتعليم الحديث" 
    
    encoded_msg = secret_text.encode('utf-8')
    header = str(len(encoded_msg)).zfill(16) 
    full_msg_bits = text_to_bits(header) + text_to_bits(secret_text)
    
    flat_img = img.flatten()
    
    for i in range(len(full_msg_bits)):
        bit = int(full_msg_bits[i])
        flat_img[i] = (flat_img[i] & 254) | bit
        
    encoded_img = flat_img.reshape(img.shape)
    cv2.imwrite(output_path, encoded_img)
    
    print("1. Encoding Complete.")

    check_img = cv2.imread(output_path)
    flat_check = check_img.flatten()
    
    header_bits = ""
    for i in range(128):
        header_bits += str(flat_check[i] & 1)
    
    header_text = bits_to_text(header_bits)
    msg_len = int(header_text)
    
    msg_bits = ""
    for i in range(128, 128 + (msg_len * 8)):
        msg_bits += str(flat_check[i] & 1)
        
    final_message = bits_to_text(msg_bits)
    print(f"2. Extracted Message: \n{final_message}")