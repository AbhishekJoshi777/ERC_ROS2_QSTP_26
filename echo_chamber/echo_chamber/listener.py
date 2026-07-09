#!usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class ListenerNode(Node):
    def __init__(self):
        super().__init__("listener")
        self.listener_subscriber=self.create_subscription(Float32,"/random_number",self.listener_callback,10)
    
    def listener_callback(self,msg:Float32):
        msg_new=Float32()
        msg_new.data=msg.data*2
        self.get_logger().info("Received:"+str(msg.data)+" Multiplied value:"+str(msg_new.data))
        

def main(args=None):
    rclpy.init(args=args)
    node=ListenerNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__=="__main__":
    main()
