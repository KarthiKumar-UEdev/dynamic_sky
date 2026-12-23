"""Adds the Dynamic Sky button to the Unreal Editor. Unreal runs this file by itself at startup."""
import unreal

PANEL = "/DynamicSky/Editor/EUW_DynamicSky"
COMMAND = (
    "import unreal; "
    "unreal.get_editor_subsystem(unreal.EditorUtilitySubsystem)"
    ".spawn_and_register_tab(unreal.load_asset('%s'))" % PANEL
)


def add_button(menu_name, section, kind):
    menu = unreal.ToolMenus.get().extend_menu(menu_name)
    entry = unreal.ToolMenuEntry(name="DynamicSky", type=kind)
    entry.set_label("Dynamic Sky")
    entry.set_tool_tip("Open the sky, weather and season controls")
    entry.set_icon("EditorStyle", "ClassIcon.SkyLight")
    entry.set_string_command(unreal.ToolMenuStringCommandType.PYTHON, "", COMMAND)
    menu.add_menu_entry(section, entry)


add_button("LevelEditor.MainMenu.Tools", "DynamicSky", unreal.MultiBlockType.MENU_ENTRY)
add_button("LevelEditor.LevelEditorToolBar.User", "DynamicSky", unreal.MultiBlockType.TOOL_BAR_BUTTON)
unreal.ToolMenus.get().refresh_all_widgets()
