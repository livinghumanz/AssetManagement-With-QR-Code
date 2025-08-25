import pyqrcode
import png
from pyqrcode import QRCode
import json
# import msvcrt
import os
  
  
# String which represents the QR code
  
# Generate QR code
# for i,j in zip([b1,b2,s1,s2],['bookqr_12345.png','bookqr_11345.png','studentqr_111.png','studentqr_121.png']):
#     url = pyqrcode.create(i)
#     print(i,j)  
#     # Create and save the png file naming "myqr.png"
#     url.png(j, scale = 6)
ch = b'\r'
assetDic ={}
idDic = {}

while(ch != b'\x1b'):
    # Asset_path = "{0}".format(os.getcwd()+"\\Asset_management\\AssetQR\\")
    # borrower_path = "{0}".format(os.getcwd()+"\\Asset_management\\borrowers\\")
    ID_QRCode = input("please enter ID number: ")
    borrower_path = "{0}borrowerId_{1}.png".format(os.getcwd()+"\\Asset_management\\borrowers\\",ID_QRCode)
    idDic[ID_QRCode] = {'name':input("Enter name for {0}".format(ID_QRCode)),'path':"borrowerId_{0}.png".format(ID_QRCode)}
    url = pyqrcode.create(ID_QRCode)
    # Create and save the png file naming "myqr.png"
    url.png(borrower_path, scale = 6)

    Asset_QRCode = input("Asset details coma(',') separated (ID, type, base location, description ) :\n ")
    Asset_path = "{0}AssetId_{1}.png".format(os.getcwd()+"\\Asset_management\\AssetQR\\",Asset_QRCode.split(',')[0])
    assetDic[Asset_QRCode.split(',')[0]]={'description':''.join(Asset_QRCode.split(',')[1::]),'path':"AssetId_{0}.png".format(Asset_QRCode.split(',')[0])}
    urlAsset = pyqrcode.create(Asset_QRCode)
    # Create and save the png file naming "myqr.png"
    urlAsset.png(Asset_path, scale = 6)
    print("press any key to continue, esc to finish. \n")
    # ch = msvcrt.getch()

jsonpath = os.getcwd()+"\\Asset_management\\"
if 'assetList.json' not in os.listdir(jsonpath):
    asset_json = open("{0}assetList.json".format(jsonpath),'x')
else:
    asset_json = open("{0}assetList.json".format(jsonpath),'a')
json.dump(assetDic,asset_json)
#print(assetDic,"\n",idDic)

if 'IDList.json' not in os.listdir(jsonpath):
    id_json = open("{0}IDList.json".format(jsonpath),'x')
else:
    id_json = open("{0}IDList.json".format(jsonpath),'a')
json.dump(idDic,id_json)

# import glob
# import cv2
# import pandas as pd
# import pathlib
