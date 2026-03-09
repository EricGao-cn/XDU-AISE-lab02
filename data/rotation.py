#!/usr/bin/env python 
# -*- coding:utf-8 -*-
import random
import glob
import numpy as np
import os
import math
from math import *
import cv2

# import torch
# import torchvision
# from torchvision import transforms as tfs
# from torchvision.transforms import RandomRotation

from PIL import Image

img_Lists = [] 

#dir for rotating image
img_dir = "/home/my/Documents/obj_detect/shanghaibiaozhu/score_1119/images/r_o"
#dir for rotated image
img_target_dir = "/home/my/Documents/obj_detect/shanghaibiaozhu/score_1119/images/rrr"
#dir for rotating label
txt_dir = "/home/my/Documents/obj_detect/shanghaibiaozhu/score_1119/labels/r_o"
#dir for rotated label 
txt_target_dir = "/home/my/Documents/obj_detect/shanghaibiaozhu/score_1119/labels/rrr"

# img_box_dir = "/home/my/Documents/obj_detect/shanghaibiaozhu/test_set/rotation/res/box/"

img_Lists = glob.glob(img_dir + '/*.jpg')

img_basenames = []  # e.g. 100.jpg
for item in img_Lists:
    img_basenames.append(os.path.basename(item))

img_names = []  # e.g. 100
for item in img_basenames:
    temp1, temp2 = os.path.splitext(item)
    img_names.append(temp1)

#rotate per image
for img in img_names:

    im = cv2.imread((img_dir + '/' + img + '.jpg'))

    height,width=im.shape[:2]
    ###########90 逆时针 -90 顺时针
    degree= -90
    #旋转后的尺寸
    heightNew=int(width*fabs(sin(radians(degree)))+height*fabs(cos(radians(degree)))) # 这个公式参考之前内容
    widthNew=int(height*fabs(sin(radians(degree)))+width*fabs(cos(radians(degree))))
     
    matRotation=cv2.getRotationMatrix2D((width/2,height/2),degree,1)
     
    matRotation[0,2] +=(widthNew-width)/2  # 因为旋转之后,坐标系原点是新图像的左上角,所以需要根据原图做转化
    matRotation[1,2] +=(heightNew-height)/2  
     
    rot_im=cv2.warpAffine(im,matRotation,(widthNew,heightNew),borderValue=(255,255,255))
    cv2.imwrite((img_target_dir + '/' + img + 'r.jpg'),rot_im)

    # open the crospronding txt file
    gt = open((txt_dir + '/' + img + '.txt')).read().splitlines()

    txt_file = open((txt_target_dir + '/' + img + 'r.txt') ,'w')

    image=rot_im

    for img_each_label in gt:
        gt_ind = img_each_label.split(' ')
        point_coordinates = []
        bbox = []
        line = ''
        for i in range(5):  #class x y w h
            point_coordinates.append(float(gt_ind[i]))   
        #coordinate rotate
        ############顺时针90 -90##############
        if degree==-90:
            rotated_x = 1-point_coordinates[2]
            rotated_y = point_coordinates[1]
            line = str(point_coordinates[0])+' '+ str(rotated_x) + ' ' + str(rotated_y) + ' '+str(point_coordinates[4])+' '+str(point_coordinates[3])
        ##############逆时针90 90##############
        elif degree==90:
            rotated_x = point_coordinates[2]
            rotated_y = 1-point_coordinates[1]
            line = str(point_coordinates[0])+' '+ str(rotated_x) + ' ' + str(rotated_y) + ' '+str(point_coordinates[4])+' '+str(point_coordinates[3])
        

        # for i in range(0, 5, 2):
        #     x = point_coordinates[i]
        #     y = point_coordinates[i + 1]
        #     angle = 30 * math.pi / 180.0
        #     rotated_x = x * math.cos(angle) - y * math.sin(angle) - 0.5 * width * math.cos(angle) + 0.5 * height * math.sin(
        #     angle) + 0.5 * widthNew
        #     rotated_y = x * math.sin(angle) + y * math.cos(angle) - 0.5 * width * math.sin(angle) - 0.5 * height * math.cos(
        #     angle) + 0.5 * heightNew
        #     line = line  + str(int(rotated_x)) + ',' + str(int(rotated_y)) + ','
        #     bbox.append(int(rotated_x))
        #     bbox.append(int(rotated_y))

        #写入txt文件
        txt_file.write(line+'\n')

    # cv2.imwrite((img_box_dir + '/' + img + '.jpg'),image)


