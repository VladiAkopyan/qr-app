import qrcode
import validators

def create_qrcode(url):
    result = validators.url(url)
    if not validators.url(url):
        return "the link has errors"
    else:
        image = qrcode.make(url)
        image.save('my_qrcode.png')
        return True