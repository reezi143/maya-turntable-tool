import maya.cmds as cmds
import math

#function to create turntable
def create_turntable(radius, frames, offset, reverse_spin=False):
    # create turntable for selected obj in program; get select obj for turntable

    # selected model
    selected_obj = cmds.ls(selection=True)
    # what if no selection?

    # obj position
    obj_position = cmds.xform(selected_obj[0], q=True, ws=True, t=True)

    # create camera and set position based on given distance/camera spin radius
    camera = cmds.camera()[0]

    # set position based on given radius/camera spin radius
    cmds.xform(camera, ws=True, t=(obj_position[0] + radius, obj_position[1], obj_position[2]))

    # get camera pointed at obj
    cmds.aimConstraint(selected_obj[0], camera, 
                    aimVector=(0, 0, -1), upVector=(0, 1, 0), worldUpType="vector", worldUpVector=(0, 1, 0))

    # create animation based on desired frame rate
    for frame in range(0, frames + 1): # FIND DIFFERENT WAY FOR CAMERA ANGLE OFFSET???
        # camera pos with the given angle offset
        # allow user to choose camera angle; the angle at which the camera can be offset from its default
        angle = math.radians(((frame / frames) * 360 + offset) % 360)  
        # ^^ ivokes user chosen angle offset and adds it to the camera angle

        # allow user to choose camera spin direction
        if reverse_spin is True:
            # reverses the default camera spin direction
            angle = -angle

        x = obj_position[0] + radius * math.cos(angle)
        z = obj_position[2] + radius * math.sin(angle)

        cmds.xform(camera, ws=True, t=(x, obj_position[1], z))
        cmds.setKeyframe(camera, attribute="translateX", t=frame)
        cmds.setKeyframe(camera, attribute="translateZ", t=frame)

    # anim ends with user given frame total; if frames = 10, anim max frames is 10
    cmds.playbackOptions(min=0, max=frames)
    



# function for gui

# ui

# add button to shelf