#!/usr/bin/env python3
import rospy
from ros_tutorials_service.srv import AddTwoInts, AddTwoIntsResponse

def handle_add_two_ints(req):
    method = rospy.get_param('/calculation_method', 1)

    if method == 1:
        result = req.a + req.b
        method_name = "addition"
    elif method == 2:
        result = req.a - req.b
        method_name = "subtraction"
    elif method == 3:
        result = req.a * req.b
        method_name = "multiplication"
    elif method == 4:
        if req.b == 0:
            result = 0
        else:
            result = req.a // req.b
        method_name = "division"
    else:
        result = req.a + req.b
        method_name = "default addition"

    rospy.loginfo("method=%d (%s), a=%d, b=%d, result=%d",
                  method, method_name, req.a, req.b, result)

    return AddTwoIntsResponse(result)

def add_two_ints_server():
    rospy.init_node('add_two_ints_server')
    rospy.set_param('/calculation_method', 1)
    service = rospy.Service('add_two_ints', AddTwoInts, handle_add_two_ints)
    rospy.loginfo("Parameter service server is ready.")
    rospy.spin()

if __name__ == "__main__":
    add_two_ints_server()
