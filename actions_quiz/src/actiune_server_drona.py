#! /usr/bin/env python
import rospy
import actionlib
from std_msgs.msg import Empty
from actions_quiz.msg import comanda_dronaAction, comanda_dronaFeedback

class ServerDrona:
    def _init_(self):
        self.server = actionlib.SimpleActionServer('/drona_pornire', comanda_dronaAction, self.callback, False)
        self.server.start()
        self.pub_decolare = rospy.Publisher('/ardrone/takeoff', Empty, queue_size=1)
        self.pub_aterizeaza = rospy.Publisher('/ardrone/land', Empty, queue_size=1)
        self.rate = rospy.Rate(1)
        self.empty = Empty()

    def callback(self, goal):
        feedback = comanda_dronaFeedback()
        if goal.comanda == "TAKEOFF":
            self.pub_decolare.publish(self.empty)
            while not rospy.is_shutdown():
                if self.server.is_preempt_requested():
                    break
                feedback.status = "takeoff"
                self.server.publish_feedback(feedback)
                self.rate.sleep()
        elif goal.comanda == "LAND":
            self.pub_aterizeaza.publish(self.empty)
            feedback.status = "landing"
            self.server.publish_feedback(feedback)
            self.rate.sleep()
        self.server.set_succeeded()

if __name__ == '__main__':
    rospy.init_node('LoleksiBolek')
    ServerDrona()
    rospy.spin()
