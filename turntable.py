import maya.cmds as cmds
import math

def create_turntable(radius, frames, offset, reverse_spin):
    selected_obj = cmds.ls(selection=True)
    obj_position = cmds.xform(selected_obj[0], q=True, ws=True, t=True)
    camera = cmds.camera()[0]
    cmds.xform(camera, ws=True, t=(obj_position[0] + radius, obj_position[1], obj_position[2]))
    cmds.aimConstraint(selected_obj[0], camera, 
                    aimVector=(0, 0, -1), upVector=(0, 1, 0), worldUpType="vector", worldUpVector=(0, 1, 0))
    for frame in range(0, frames + 1): 
        angle = math.radians(((frame / frames) * 360 + offset) % 360)  
        if reverse_spin:
            angle = -angle
        x = obj_position[0] + radius * math.cos(angle)
        z = obj_position[2] + radius * math.sin(angle)
        cmds.xform(camera, ws=True, t=(x, obj_position[1], z))
        cmds.setKeyframe(camera, attribute="translateX", t=frame)
        cmds.setKeyframe(camera, attribute="translateZ", t=frame)
    cmds.playbackOptions(min=0, max=frames)
    

def turntable_gui():
    if cmds.window("turntableGUI", exists=True):
        cmds.deleteUI("turntableGUI", window=True)
    window = cmds.window("turntableGUI", title="Create a Turntable!", widthHeight=(300, 220))
    cmds.columnLayout(adjustableColumn=True)
    cmds.text(label="Settings")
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
    cmds.showWindow(window)
    
    shelf_name = "Custom"
    cmds.shelfButton(label="Create a Turntable!", parent=shelf_name, 
        image="turntableIcon.png", command="turntable_gui()", style="iconOnly")


turntable_gui()

