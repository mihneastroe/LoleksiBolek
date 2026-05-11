#!/usr/bin/env python

import rospy
from services_quiz.srv import serviciu
import sys

rospy.init_node('LoleksiBolek')

rospy.wait_for_service('/move_robot')

move_robot = rospy.ServiceProxy('/move_robot', serviciu)

response = move_robot()  

if response.succes:
    print("Did it achieve it?")
