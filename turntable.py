import maya.cmds as cmds
import math

#function to create turntable
def create_turntable(radius, frames, offset, reverse_spin):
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
        if reverse_spin:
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

def turntable_gui():

    if cmds.window("turntableGUI", exists=True):
        cmds.deleteUI("turntableGUI", window=True)

    # create window
    window = cmds.window("turntableGUI", title="Create a Turntable!", widthHeight=(300, 220))
    
    # create layoout
    cmds.columnLayout(adjustableColumn=True)
    
    # user settings ui
    cmds.text(label="Settings") # title

    radius_text_box = cmds.floatFieldGrp(label="Camera Distance/Radius:", value1=10.0)
    frames_text_box = cmds.intFieldGrp(label="Total Frames:", value1=240)
    angle_offset_text_box = cmds.floatFieldGrp(label="Angle Offset:", value1=0.0)
    
    reverse_checkbox = cmds.checkBox(label="Reverse the Camera Spin Direction?", value=False)
    
    cmds.button(label="Create Turntable", 
                command=lambda x: create_turntable(
                    cmds.floatFieldGrp(radius_text_box, q=True, value1=True),
                    cmds.intFieldGrp(frames_text_box, q=True, value1=True),
                    cmds.floatFieldGrp(angle_offset_text_box, q=True, value1=True),  
                    cmds.checkBox(reverse_checkbox, q=True, value=True)  
                ))

    # show window
    cmds.showWindow(window)

# Show the UI
turntable_gui()


# add button to shelf

shelf_name = "Custom"

cmds.shelfButton(label="Create a Turntable!", parent=shelf_name, 
    image="turntableIcon.png", command="turntable_gui()", style="iconOnly")