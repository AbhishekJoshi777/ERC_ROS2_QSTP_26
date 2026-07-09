#!usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class TalkerNode(Node):
    def __init__(self):
        super().__init__("talker")
        self.talker_publisher=self.create_publisher(Float32,"/random_number",10)
        self.talker_timer=self.create_timer(1.0,self.talker_callback)
    
    
    def talker_callback(self):
        number=Float32()
        number.data=random.uniform(0.0,100.0)
        self.get_logger().info("The random number is:"+str(number.data))
        self.talker_publisher.publish(number)
        

def main(args=None):
    rclpy.init(args=args)
    node=TalkerNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__=="__main__":
    main()