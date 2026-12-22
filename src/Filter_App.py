
import cv2
import streamlit as st
import numpy as np
from PIL import Image
st.title('Filters Application')

def black_white(img):
    gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return gray_image

def pencil_sketch(img, ksize = 5):
    blur = cv2.GaussianBlur(img, (ksize, ksize), 0,0)
    sketch, _ = cv2.pencilSketch(blur)
    return sketch

def HDR(img, level = 50, sigma_s = 10, sigma_r = 0.1):
    bright = cv2.convertScaleAbs(img, beta = level)
    hd_image = cv2.detailEnhance(bright, sigma_s= sigma_s, sigma_r= sigma_r)
    return hd_image

def Brightness(img, level = 50):
    bright = cv2.convertScaleAbs(img, beta = level)
    return bright

def style_image(img, ksize = 5, sigma_s = 10, sigma_r = 0.1):
    blur = cv2.GaussianBlur(img, (ksize, ksize), 0,0)
    style = cv2.stylization(blur, sigma_s= sigma_s, sigma_r= sigma_r)
    return style


upload = st.file_uploader('Choose an Image', type = ['png', 'jpeg', 'jpg'])

if upload is not None:
    img = Image.open(upload) #read image
    img = np.array(img)

    original_image, output_image = st.columns(2)

    with original_image:
        st.header('Original Image:')
        st.image(img, width=700)

    st.header('Filters List:')
    options = st.selectbox('Select Filters', ('None', 'black_white', 'pencil_sketch', 'HDR', 'Brightness', 'style_image'))


    if options == 'None':
        output = img

    elif options == 'black_white':
        output = black_white(img)

    elif options == 'pencil_sketch':
        kvalue = st.slider('Kernel Size', 1, 9, 5, step = 2)
        output = pencil_sketch(img, kvalue)

    elif options == 'HDR':
        level = st.slider('level', -100, 100, 50, step = 5)
        sigma_s = st.slider('sigma_s', 5, 10, 10, step = 1)
        sigma_r = st.slider('sigma_r', 0.0, 1.0, 0.5, step = 0.1)
        output = HDR(img, level = level, sigma_s= sigma_s, sigma_r= sigma_r)

    elif options == 'Brightness':
        level = st.slider('level', -100, 100, 50, step = 5)
        output = Brightness(img, level = level)


    elif options == 'style_image':
        ksize = st.slider('Kernel Size', 1, 9, 3, step = 2)
        sigma_s = st.slider('sigma_s', 5, 10, 10, step = 1)
        sigma_r = st.slider('sigma_r', 0.0, 1.0, 0.5, step = 0.1)
        output = style_image(img, ksize, sigma_s, sigma_r)
        
    with output_image:
        st.header('Output Image:')
        st.image(output, width=700)
