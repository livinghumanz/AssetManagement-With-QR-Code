import glob
import cv2
import pathlib
import json
import os
import time

def read_qr_code(filename,frame=""):
    """Read an image and read the QR code.
    
    Args:
        filename (string): Path to file
    
    Returns:
        qr (string): Value from QR code
    """
    
    try:
        #img = cv2.imread(filename)
        detect = cv2.QRCodeDetector()
        value, points, straight_qrcode = detect.detectAndDecode(frame)
        return value
    except:
        return

def scanQrCode(txt):
    # define a video capture object
    vid = cv2.VideoCapture(0)
    detector = cv2.QRCodeDetector()
    while True:
        # Capture the video frame by frame
        ret, frame = vid.read()
        font = cv2.FONT_HERSHEY_SIMPLEX
        cv2.putText(frame, 
                txt, 
                (50, 50), 
                font, 1, 
                (0, 0, 255), 
                2, 
                cv2.LINE_4)
        
        # Display the resulting frame
        cv2.imshow('frame', frame)

        data, bbox, straight_qrcode = detector.detectAndDecode(frame)
        #print(data,bbox,straight_qrcode)
        if len(data) > 0:
            print(data)
            break
        
        # the 'q' button is set as the
        # quitting button you may use any
        # desired button of your choice
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    # After the loop release the cap object
    vid.release()
    # Destroy all the windows
    cv2.destroyAllWindows()
    return data


def checkin_and_checkout_book(bid,sub):
    
    with open("/home/ramesh/Public/ROS_Shared/flask_proj/Hackathon_AI/pyapp/books.json") as asset,open("/home/ramesh/Public/ROS_Shared/flask_proj/Hackathon_AI/pyapp/booked.json") as bk, open("/home/ramesh/Public/ROS_Shared/flask_proj/Hackathon_AI/pyapp/subscriberlist.json") as sb :
        books = json.load(b)
        recommed = json.load(rec)
        if False == (os.stat('/home/ramesh/Public/ROS_Shared/flask_proj/Hackathon_AI/pyapp/booked.json').st_size==0):
            booked = json.load(bk)
        else:
            booked={}
        subscriber = json.load(sb)
    flag = False
    book= bid #input("enter book id: ")
    stid = sub #input("enter subscriber id:  ")

    rec_text=""

    if book in list(books.keys()) and stid in list(subscriber.keys()):

        if book not in booked.keys():
            rec_text="thanks for vising the library, you have checked in  "
            booked[book]=stid
            with open("/home/ramesh/Public/ROS_Shared/flask_proj/Hackathon_AI/pyapp/booked.json","w") as b:
                json.dump(booked,b)
            print(booked)

        else:
            flag= True
            rec_text="thanks for vising the library, you have returned  "
        a=books[book]['name'] + " by "+ books[book]['author']
        print(recommed[book])
        a+= ", we recomend you to read "+books[recommed[book][0]]['name'] + " by " + books[recommed[book][0]]['author'] + " and "+ books[recommed[book][1]]['name'] + " by " + books[recommed[book][1]]['author']
        rec_text+=a
        if flag == True:
            del booked[book]
            with open("/home/ramesh/Public/ROS_Shared/flask_proj/Hackathon_AI/pyapp/booked.json","w") as b:
                json.dump(booked,b)
            print(booked)
        mailmsg="ssh pi@192.168.204.102 python /home/pi/send_mailargv.py \'{a}\' \'{b}\' ".format(a="_".join(rec_text.split()),b="psairam05@gmail.com")
        os.system(mailmsg)
    else:
        print("sorry no Asset listed !!")
        

# import msvcrt
if __name__ == "__main__":
    while True:
        print("press any key to log Asset against you, \'esc\' to Quit \n")
    
        # else:
        QrAsset = scanQrCode('Scan your Asset QR code, press \'q\' to exit')
        QrSub = scanQrCode('Scan your User ID code, press \'q\' to exit')
        print(QrAsset,QrSub)
        # checkin_and_checkout_book(QrAsset,QrSub)




# fire alert

# if __name__ == "__main__":
#     rec_text = "Fire Alert in the building !!!"
#     mailmsg="ssh pi@192.168.29.141 python /home/pi/send_mailargv.py \'{a}\' \'{b}\' ".format(a="_".join(rec_text.split()),b="venugopalyadav278@gmail.com")
#     for i in range(5):
#         os.system(mailmsg)
#         time.sleep(5)