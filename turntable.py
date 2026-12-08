import maya.cmds as cmds

#function to create turntable
def create_turntable(distance, frames, angle):
    # create turntable for selected obj in program; get select obj for turntable

    # selected model
    selected_obj = cmds.ls(selection=True)
    # what if no selection?

    # obj position
    obj_position = cmds.xform(selected_obj[0], q=True, ws=True, t=True)

    # create camera and set position based on given distance/camera spin radius
    camera = cmds.camera()[0]

    # set position based on given distance/camera spin radius
    cmds.xform(camera, ws=True, t=(obj_position[0] + distance, obj_position[1], obj_position[2]))

    # get camera pointed at obj
    cmds.aimConstraint(selected_obj[0], camera, 
                    aimVector=(0, 0, -1), upVector=(0, 1, 0), worldUpType="vector", worldUpVector=(0, 1, 0))
    #  aimVector:
    #   Set the aim vector. This is the vector in local coordinates that points at the target. 
    #   If not given at creation time, the default value of (1.0, 0.0, 0.0) is used.
    # upVector:
        # Set local up vector. This is the vector in local coordinates that aligns with the world up vector. 
        # If not given at creation time, the default value of (0.0, 1.0, 0.0) is used.
    # worldUpType:
        # 	Set the type of the world up vector computation. The worldUpType can have one of 5 values: 
        #   "scene", "object", "objectrotation", "vector", or "none".
        #   If the value is "vector", the upVector is aligned with worldUpVector as closely 
        #   as possible and worldUpMatrix is ignored. 
    # worldUpVector:
    #   Set world up vector. This is the vector in world coordinates that up vector should align with. 
    #   See -wut/worldUpType (below)for greater detail. If not given at creation time, 
    #   the default value of (0.0, 1.0, 0.0) is used.

    # create animation based on desired frame rate

    # allow user to choose camera spin direction

    # allow user to choose camera angle

# function for gui

# ui

# add button to shelf