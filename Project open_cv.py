import cv2

image  = cv2.imread('fire-dragon-menacing-black-body-uqp2uj30eoedyoob.jpg')
image_2 = cv2.imread('fire-dragon-menacing-black-body-uqp2uj30eoedyoob.jpg')
image_3 = cv2.imread('fire-dragon-menacing-black-body-uqp2uj30eoedyoob.jpg')

image.resize((200,200))
image_2.resize((400,400))
image_3.resize((600,600))

cv2.namedWindow('Loaded Image', cv2.WINDOW_NORMAL)


cv2.waitKey(0)
cv2.destroyAllWindows()