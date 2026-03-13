bl_info = {
    "name": "Toggle Interpolation (Bezier/Constant)",
    "author": "Matejlipton",
    "version": (1, 1),
    "blender": (3, 0, 0),
    "location": "Animation > Keybind",
    "description": "Toggles selected keyframes between Bezier and Constant",
    "category": "Animation",
}

import bpy

class ACTION_OT_toggle_interpolation(bpy.types.Operator):
    """Toggle between Bezier and Constant interpolation"""
    bl_idname = "action.toggle_interpolation"
    bl_label = "Toggle Interpolation"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        # We try to find the active f-curve to 'read' the current state
        active_fcurve = getattr(context, "active_editable_fcurve", None)
        
        # Default behavior if we can't find a curve or it's not Bezier
        target_mode = 'BEZIER'
        
        if active_fcurve and active_fcurve.keyframe_points:
            # Check the first keyframe of the active curve
            current_type = active_fcurve.keyframe_points[0].interpolation
            if current_type == 'BEZIER':
                target_mode = 'CONSTANT'
        
        # Apply the toggle to ALL selected keyframes across all curves
        try:
            bpy.ops.action.interpolation_type(type=target_mode)
        except Exception as e:
            self.report({'WARNING'}, f"Could not set interpolation: {e}")
            
        return {'FINISHED'}

def register():
    bpy.utils.register_class(ACTION_OT_toggle_interpolation)

def unregister():
    bpy.utils.unregister_class(ACTION_OT_toggle_interpolation)

if __name__ == "__main__":
    register()