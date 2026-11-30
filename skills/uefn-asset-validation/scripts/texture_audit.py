# UEFN texture audit: read-only report. UNTESTED in a live editor.
# Rules from Epic "Textures Best Practices" (Fortnite docs). Confirm with Project Validation.
import unreal

ROOT = "/YourProjectName/"   # your project's content path in the Content Browser
LIMIT = 2000                 # keep runs short: the editor freezes while this runs

def pow2(n):
    return n > 0 and (n & (n - 1)) == 0

def source_dims(ad, tex):
    tag = str(ad.get_tag_value("Dimensions") or "")
    if "x" in tag:
        try:
            w, h = tag.lower().split("x")[:2]
            return int(float(w)), int(float(h))
        except ValueError:
            pass
    return tex.blueprint_get_size_x(), tex.blueprint_get_size_y()

reg = unreal.AssetRegistryHelpers.get_asset_registry()
rows = []
for ad in reg.get_assets_by_path(ROOT, recursive=True)[:LIMIT]:
    cls = str(ad.asset_class_path.asset_name)
    if cls not in ("Texture2D", "TextureCube"):
        continue
    tex = unreal.EditorAssetLibrary.load_asset(str(ad.package_name))
    if tex is None:
        continue
    w, h = source_dims(ad, tex)
    ui = tex.get_editor_property("lod_group") == unreal.TextureGroup.TEXTUREGROUP_UI
    bias = max(0, int(tex.get_editor_property("lod_bias")))
    cap = int(tex.get_editor_property("max_texture_size") or 0)
    cw, ch = max(1, w >> bias), max(1, h >> bias)          # rough cooked estimate
    if cap > 0:
        cw, ch = min(cw, cap), min(ch, cap)
    padded = tex.get_editor_property("power_of_two_mode") != unreal.TexturePowerOfTwoSetting.NONE
    issues = []
    if max(w, h) > 4096:
        issues.append("source > 4096")
    if ui:
        if max(cw, ch) > 2048:
            issues.append("UI > 2048")
    elif cw * ch >= 1024 * 1024:
        limit = 1024 if cls == "TextureCube" else 2048
        if max(cw, ch) > limit:
            issues.append("cooked ~%dx%d > %d" % (cw, ch, limit))
        if not padded and not (pow2(cw) and pow2(ch)):
            issues.append("not power of two")
        if tex.get_editor_property("never_stream"):
            issues.append("Never Stream on")
        if tex.get_editor_property("mip_gen_settings") == unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS:
            issues.append("NoMipmaps")
    if issues:
        rows.append("%s  %dx%d  %s" % (ad.package_name, w, h, "; ".join(issues)))

unreal.log("Texture audit: %d problem texture(s) under %s" % (len(rows), ROOT))
for r in rows:
    unreal.log_warning(r)
