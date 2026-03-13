bl_info = {
    "name": "Toggle Interpolation (Bezier/Constant)",
    "author": "Matejlipton",
    "version": (1, 2),
    "blender": (3, 0, 0),
    "location": "Animation > Keybind",
    "description": "Toggles selected keyframes between Bezier and Constant directly via data",
    "category": "Animation",
}

import bpy

class ACTION_OT_toggle_interpolation(bpy.types.Operator):
    """Toggle between Bezier and Constant interpolation"""
    bl_idname = "action.toggle_interpolation"
    bl_label = "Toggle Interpolation"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        # This ensures the script only runs if there are actually editable animation curves
        return getattr(context, "selected_editable_fcurves", None) is not None

    def execute(self, context):
        fcurves = context.selected_editable_fcurves
        if not fcurves:
            return {'CANCELLED'}

        # 1. Look at the first selected keyframe to decide the toggle direction
        target_mode = 'BEZIER' 
        found_selected_key = False
        
        for fcurve in fcurves:
            for kp in fcurve.keyframe_points:
                if kp.select_control_point:
                    if kp.interpolation == 'BEZIER':
                        target_mode = 'CONSTANT'
                    found_selected_key = True
                    break
            if found_selected_key:
                break
                
        if not found_selected_key:
            self.report({'WARNING'}, "No keyframes selected")
            return {'CANCELLED'}

        # 2. Apply the new interpolation directly to the data of all selected keys
        for fcurve in fcurves:
            for kp in fcurve.keyframe_points:
                if kp.select_control_point:
                    kp.interpolation = target_mode
                    
        # 3. Force the animation windows to refresh so you see the change instantly
        for area in context.screen.areas:
            if area.type in ('GRAPH_EDITOR', 'DOPESHEET_EDITOR'):
                area.tag_redraw()

        return {'FINISHED'}

def register():
    bpy.utils.register_class(ACTION_OT_toggle_interpolation)

def unregister():
    bpy.utils.unregister_class(ACTION_OT_toggle_interpolation)

if __name__ == "__main__":
    register()