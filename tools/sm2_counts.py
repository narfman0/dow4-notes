"""Triangles per LOD of the sample models in Saber's SM2 Mod Tools (Steam app 3856330), assembled into whole characters.
Needs the Mod Tools installed; holds part names only, none of Saber's data. Run: blender -b --factory-startup -P sm2_counts.py
Prints RESULT json; check pictures and sm2sets.json go to the temp folder."""
import bpy, json, mathutils, os, tempfile
R = os.path.expanduser("~") + "/.local/share/Steam/steamapps/common/Warhammer 40,000 Space Marine 2 - Mod Tools/ModelConverter/PremadeTemplates/"
S = tempfile.gettempdir() + "/"
TITUS = """titus_torso_01 titus_legs_01 titus_hand_L_01 titus_hand_R_01 titus_sholder_armor_L_01 titus_sholder_armor_R_01 backpack
 tbrd_01_bck_REND tbrd_01_frnt_REND cloth_stamp_leg stamp_R_01_REND stamp_R_02_REND stamp_R_03_REND""".split()
MARINE = """soldier_torso_base torso_l_greaver torso_r_greave torso_l_gauntlet torso_r_gauntlet torso_l_pauldron torso_r_pauldron torso_chest1 torso_chest2 torso_chest3 torso_chest4 cuirasse_shared_base cuirasse_shared_part_T soldier_arm_L_01 soldier_arm_R_01 soldier_hand_L_01 soldier_hand_R_01
 soldier_boot_L_01 soldier_boot_R_01 soldier_shin_L_01 soldier_shin_R_01 soldier_knee_L_01 soldier_knee_R_01 soldier_shoulder_L_01
 soldier_shoulder_R_01 soldier_backpack soldier_backpack_cap_01 soldier_belt_base soldier_neck_01
 helmet_shared_base helmet_shared_base_glass helmet_shared_base_lenses""".split()
ORNATE = """soldier_torso_base torso_l_greaver torso_r_greave torso_l_gauntlet torso_r_gauntlet torso_l_pauldron torso_r_pauldron torso_chest1 torso_chest2 torso_chest3 torso_chest4 soldier_cuirasse_02 soldier_arm_L_03 soldier_arm_R_02 soldier_hand_L_01 soldier_hand_R_01
 soldier_boot_L_01 soldier_boot_R_01 soldier_shin_L_02 soldier_shin_R_02 soldier_knee_L_03 soldier_knee_R_03 soldier_shoulder_L_03
 soldier_shoulder_R_prestige_01 soldier_backpack soldier_backpack_cap_05 soldier_belt_base soldier_belt_chain_01 soldier_belt_badge_04 soldier_neck_04
 soldier_helmet_03 soldier_helmet_03_glass soldier_lenses_03 soldier_tabard_03_bttm_REND soldier_tabard_03_top_REND""".split()
SETS = {
 "cc_hormagaunt.blend": {
  "horma_plain": ["hormagaunt_mesh", "head_04", "blades_01", "chest_armor_default"],
  "horma_full": ["hormagaunt_mesh", "head_02", "blades_02", "chest_armor_addition", "spine_addition"]},
 "cc_titus.blend": {"titus_helmet": TITUS + ["helmet_01"], "titus_bare": TITUS + ["head_01"]},
 "cc_sm_constructor_soldier.blend": {"marine_plain": MARINE, "marine_ornate": ORNATE},
 "wpn_bolt_rifle_01.blend": {
  "rifle": ["base_01", "base_01_01", "base_02_01", "handguard_01", "handguard_01_01", "magazine_01", "bolt_01", "sight_telescopic_01"]},
}
out = {}
for f, sets in SETS.items():
    for name, parts in sets.items():
        bpy.ops.wm.open_mainfile(filepath=R + f, load_ui=False)
        obs = {o.name: o for o in bpy.data.objects if o.type == "MESH"}
        def tris(n):
            m = obs[n].data; m.calc_loop_triangles(); return len(m.loop_triangles)
        miss = [p for p in parts if p not in obs]
        lods, verts = [], sum(len(obs[p].data.vertices) for p in parts if p in obs)
        for k in range(6):
            t = 0
            for p in parts:
                if p not in obs: continue
                q = next((c for c in [p + f"_LOD{i}" for i in range(k, 0, -1)] if c in obs), p)
                t += tris(q)
            lods.append(t)
        # render LOD0, plain grey
        sc = bpy.context.scene
        keep = {obs[p] for p in parts if p in obs}
        for o in list(bpy.data.objects):
            if o.type in ("LIGHT", "CAMERA"): bpy.data.objects.remove(o)
        for c in bpy.data.collections: c.hide_render = False
        lo, hi = mathutils.Vector((1e9,) * 3), mathutils.Vector((-1e9,) * 3)
        dg = bpy.context.evaluated_depsgraph_get()
        nc = bpy.data.collections.new("K"); sc.collection.children.link(nc)
        for o in list(bpy.data.objects): o.hide_render = True
        for o in keep:
            me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.materials.clear()
            for v in me.vertices:
                w = o.matrix_world @ v.co
                for i in range(3): lo[i] = min(lo[i], w[i]); hi[i] = max(hi[i], w[i])
            d = bpy.data.objects.new("K_" + o.name, me); d.matrix_world = o.matrix_world; nc.objects.link(d)
        ce, sz = (lo + hi) / 2, max(hi - lo)
        cam = bpy.data.objects.new("C", bpy.data.cameras.new("C")); sc.collection.objects.link(cam); sc.camera = cam
        cam.data.type = "ORTHO"; cam.data.ortho_scale = sz * 1.15
        dr = mathutils.Vector((0.6, -1, 0.25)).normalized()
        cam.location = ce + dr * sz * 4; cam.rotation_euler = (-dr).to_track_quat("-Z", "Y").to_euler()
        cam.data.clip_end = 1000
        su = bpy.data.objects.new("S", bpy.data.lights.new("S", "SUN")); su.data.energy = 3; su.rotation_euler = (0.9, 0.2, 0.3); sc.collection.objects.link(su)
        w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.25, .27, .3, 1)
        sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 16
        sc.render.resolution_x = sc.render.resolution_y = 560; sc.render.resolution_percentage = 100
        sc.render.image_settings.file_format = "PNG"; sc.render.filepath = S + f"sm2_{name}.png"
        bpy.ops.render.render(write_still=True)
        out[name] = dict(lods=lods, blender_verts=verts, missing=miss, size=[round(x, 2) for x in hi - lo])
json.dump(out, open(S + "sm2sets.json", "w"), indent=1)
print("RESULT", json.dumps(out))
