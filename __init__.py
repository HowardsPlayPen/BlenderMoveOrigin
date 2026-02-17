import bpy
import mathutils


class OBJECT_OT_move_origin(bpy.types.Operator):
    """Set object origin to a bounding box corner and optionally move to global origin"""
    bl_idname = "object.move_object_origin"
    bl_label = "Move Object Origin"
    bl_options = {'REGISTER', 'UNDO'}

    z_choice: bpy.props.EnumProperty(
        name="Z (Up/Down)",
        items=[
            ('BOTTOM', "Bottom", "Bottom of bounding box"),
            ('TOP', "Top", "Top of bounding box"),
        ],
        default='BOTTOM',
    )

    x_choice: bpy.props.EnumProperty(
        name="X (Left/Right)",
        items=[
            ('LEFT', "Left", "Left side (negative X)"),
            ('RIGHT', "Right", "Right side (positive X)"),
        ],
        default='LEFT',
    )

    y_choice: bpy.props.EnumProperty(
        name="Y (Front/Back)",
        items=[
            ('FRONT', "Front", "Front side (negative Y)"),
            ('BACK', "Back", "Back side (positive Y)"),
        ],
        default='FRONT',
    )

    move_to_origin: bpy.props.BoolProperty(
        name="Move to Global Origin",
        description="Move the object so the new origin is at 0,0,0",
        default=True,
    )

    def _get_bbox_target(self, obj):
        """Calculate the target origin point from the object's bounding box in world space."""
        bbox_corners = [obj.matrix_world @ mathutils.Vector(c) for c in obj.bound_box]

        xs = [c.x for c in bbox_corners]
        ys = [c.y for c in bbox_corners]
        zs = [c.z for c in bbox_corners]

        x = min(xs) if self.x_choice == 'LEFT' else max(xs)
        y = min(ys) if self.y_choice == 'FRONT' else max(ys)
        z = min(zs) if self.z_choice == 'BOTTOM' else max(zs)

        return mathutils.Vector((x, y, z))

    @classmethod
    def poll(cls, context):
        return (context.active_object is not None
                and context.active_object.type == 'MESH'
                and context.mode == 'OBJECT')

    def invoke(self, context, event):
        # Store original state for undo
        self._original_cursor = context.scene.cursor.location.copy()
        return context.window_manager.invoke_props_dialog(self)

    def check(self, context):
        # Returning True causes the dialog to redraw when properties change
        return True

    def execute(self, context):
        obj = context.active_object
        scene = context.scene

        # Save original cursor location
        original_cursor = scene.cursor.location.copy()

        # Calculate target point on bounding box
        target = self._get_bbox_target(obj)

        # Set cursor to target, then set origin to cursor
        scene.cursor.location = target
        bpy.ops.object.origin_set(type='ORIGIN_CURSOR')

        # Restore cursor
        scene.cursor.location = original_cursor

        # Optionally move object to global origin
        if self.move_to_origin:
            obj.location = mathutils.Vector((0.0, 0.0, 0.0))

        return {'FINISHED'}


def menu_func(self, context):
    self.layout.operator(OBJECT_OT_move_origin.bl_idname)


def register():
    bpy.utils.register_class(OBJECT_OT_move_origin)
    bpy.types.VIEW3D_MT_object.append(menu_func)
    bpy.types.VIEW3D_MT_object_context_menu.append(menu_func)


def unregister():
    bpy.types.VIEW3D_MT_object_context_menu.remove(menu_func)
    bpy.types.VIEW3D_MT_object.remove(menu_func)
    bpy.utils.unregister_class(OBJECT_OT_move_origin)


if __name__ == "__main__":
    register()
