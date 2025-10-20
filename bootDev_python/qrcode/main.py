# string which represents the qr code
# site ="google.com"
# Generate QR code
# url_qr=pyqrcode.create(site)
# create and save the svg file naming
# url_qr.svg("great.svg", scale =8)
# create and save the png file naming
# url_qr.png('great.png',scale=6)


import pyqrcode
import png
from pyqrcode import QRCode

dese= "dese you are the best"
url_qr=pyqrcode.create(dese.encode('utf-8'))
url_qr.png('deses.png', scale=8)