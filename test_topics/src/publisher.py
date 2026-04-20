import rospy
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist

def callback(msg):
    move = Twist()



    if front > 1.0:
        move.linear.x = 0.5
        move.angular.z = 0.0
    elif front < 1.0:
        move.linear.x = 0.0
        move.angular.z = 0.5
    elif right < 1.0:
        move.linear.x = 0.0
        move.angular.z = 0.5
    elif left < 1.0:
        move.linear.x = 0.0
        move.angular.z = -0.5

    pub.publish(move)

rospy.init_node('topic_publisher')
pub = rospy.Publisher('/cmd_vel', Twist, queue_size=1)

