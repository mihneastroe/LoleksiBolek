#!/usr/bin/env python

import rospy
from services_quiz.srv import serviciu, serviciuResponse
from geometry_msgs.msg import Twist

def move(pub, linear_x=0.0, angular_z=0.0, duration=1.0):

    cmd = Twist()
    cmd.linear.x = linear_x
    cmd.angular.z = angular_z

    rate = rospy.Rate(10)
    end_time = rospy.Time.now() + rospy.Duration(duration)

    while rospy.Time.now() < end_time:
        pub.publish(cmd)
        rate.sleep()

    
    pub.publish(Twist())
    rospy.sleep(0.5)


def callback(request):

    for r in range(request.repetition):

        for i in range(4):

            move(pub, linear_x=0.3, duration=2.0)

            move(pub, angular_z=0.8, duration=2.0)

    return serviciuResponse(True, "am facut patratul")


rospy.init_node('move_robot')

pub = rospy.Publisher('/cmd_vel', Twist, queue_size=1)

service_srv = rospy.Service('/move_robot', serviciu, callback)

rospy.spin()
