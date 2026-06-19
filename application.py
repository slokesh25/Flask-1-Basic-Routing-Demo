from flask import Flask

FAI=Flask(__name__)       #FAI= Flask Application Instance(obj)

@FAI.route('/first')      #--->URL in django | route in flask - only suffix
def first():
    return 'I am Prakash'

if __name__=='__main__':
    FAI.run(debug=True)