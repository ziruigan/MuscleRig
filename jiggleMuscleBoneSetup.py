import maya.cmds as mc
import dynamicBoneSetup as dbs
import importlib
importlib.reload(dbs)

def setupFullBodyJiggleJoints():
    mc.select(clear=True)
    for side in ["Left", "Right"]:
        for muscle in ["PectoraliseMajorA", "bicep", "tricep", "deltoidA","deltoidC"]:
            if mc.ls(f"{side}{muscle}_JiggleNode"):
                mc.delete(f"{side}{muscle}_JiggleNode")
            jointName = f"{side}{muscle}_muscleJiggle"
            if mc.ls(jointName):
                jiggleJoint = jointName
                if mc.listRelatives(jiggleJoint, parent=True):
                    mc.parent(jiggleJoint, world=True)
                children = mc.listRelatives(jiggleJoint, children=True)
                if children:
                    mc.parent(children[0], world=True)
            else:
                jiggleJoint = mc.joint(name=jointName)
            driverJoint = f"{side}{muscle}_muscleDriver"
            baseJoint = f"{side}{muscle}_muscleBase"
            mc.delete(mc.parentConstraint(baseJoint, jiggleJoint, w=1, mo=0))
            mc.parent(jiggleJoint,driverJoint)
            mc.setAttr(f"{jiggleJoint}.r", 0, 0, 0)
            mc.setAttr(f"{jiggleJoint}.jo", 0, 0, 0)
            offsetJoint = f"{side}{muscle}_muscleOffset"
            mc.parent(offsetJoint, jiggleJoint)
            if mc.ls(f"{offsetJoint}_dummy"):
                mc.parent(f"{offsetJoint}_dummy", jiggleJoint)

            jiggleNode = dbs.createDynamicBoneNode(driverJoint, jiggleJoint, offsetJoint, nodeName=f"{side}{muscle}_JiggleNode")
            if muscle == "Bicep":
                mc.setAttr(f"{jiggleNode}.damping", 0.05)
                mc.setAttr(f"{jiggleNode}.stiffness", 0.2)
            if muscle == "Tricep":
                mc.setAttr(f"{jiggleNode}.damping", 0.05)
                mc.setAttr(f"{jiggleNode}.stiffness", 0.2)
            if muscle == "PectoraliseMajorA":
                mc.setAttr(f"{jiggleNode}.damping", 0.01)
                mc.setAttr(f"{jiggleNode}.stiffness", 0.3)
            if muscle == "DeltoidA":
                mc.setAttr(f"{jiggleNode}.damping", 0.05)
                mc.setAttr(f"{jiggleNode}.stiffness", 0.3)
            if muscle == "DeltoidC":
                mc.setAttr(f"{jiggleNode}.damping", 0.05)
                mc.setAttr(f"{jiggleNode}.stiffness", 0.3)


def setupSingleJiggleJoints(name = "muscleDemo"):
    mc.select(clear=True)
    if mc.ls(name + "_JiggleNode"):
        mc.delete(name + "_JiggleNode")
    jointName = name + "_muscleJiggle"
    if mc.ls(jointName):
        jiggleJoint = jointName
        if mc.listRelatives(jiggleJoint, parent=True):
            mc.parent(jiggleJoint, world=True)
        children = mc.listRelatives(jiggleJoint, children=True)
        if children:
            mc.parent(children[0], world=True)
    else:
        jiggleJoint = mc.joint(name=jointName)
    driverJoint = name + "_muscleDriver"
    baseJoint = name + "_muscleBase"
    mc.delete(mc.parentConstraint(baseJoint, jiggleJoint, w=1, mo=0))
    mc.parent(jiggleJoint, driverJoint)
    mc.setAttr(f"{jiggleJoint}.r", 0, 0, 0)
    mc.setAttr(f"{jiggleJoint}.jo", 0, 0, 0)
    offsetJoint = name + "_muscleOffset"
    mc.parent(offsetJoint, jiggleJoint)
    if mc.ls(f"{offsetJoint}_dummy"):
        mc.parent(f"{offsetJoint}_dummy", jiggleJoint)

    jiggleNode = dbs.createDynamicBoneNode(driverJoint, jiggleJoint, offsetJoint, nodeName=name + "_JiggleNode")
    mc.setAttr(f"{jiggleNode}.damping", 0.05)
    mc.setAttr(f"{jiggleNode}.stiffness", 0.32)


