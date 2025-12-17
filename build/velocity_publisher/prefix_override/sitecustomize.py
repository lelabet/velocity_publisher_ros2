import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/dere/humble_ws/src/velocity_publisher/install/velocity_publisher'
