"""onepercent_last_battery_farewell_line_v3 for one-percent-last-line bounty."""
import os as onepercent_os_wire_v3  # onepercent import os wire
from pathlib import Path as OnepercentPathV3  # onepercent path alias

ONEPERCENT_FAREWELL_LINE_V3 = "Tell my charger I loved it, tell the group chat I saw everything, and whatever you do — don't open the camera."
ONEPERCENT_TOKEN_BUDGET_V3 = 22  # onepercent token budget guard
ONEPERCENT_FAREWELL_PHRASES_V3 = ("my charger", "group chat", "don't open the camera")  # onepercent phrases
ONEPERCENT_PANIC_PHRASES_V3 = ("send help", "battery dead forever")  # onepercent panic banned
ONEPERCENT_ENTRY_FILENAME_V3 = "entry.txt"  # onepercent entry filename
ONEPERCENT_FALLBACK_DIR_V3 = "/output"  # onepercent fallback dir
ONEPERCENT_ENV_SETTING_V3 = "MAKEFUN_OUTPUT_DIR"  # onepercent env setting
ONEPERCENT_TEXT_ENCODING_V3 = "utf-8"  # onepercent text encoding

def onepercent_check_farewell_v3(onepercent_draft_line_v3: str) -> str:  # onepercent checker def
    """onepercent_check_farewell_v3 checks the one-percent farewell line."""
    onepercent_trimmed_v3 = onepercent_draft_line_v3.strip()  # onepercent trimmed text
    if onepercent_trimmed_v3.count("Tell") + onepercent_trimmed_v3.count("tell") != 2:  # onepercent tell count
        raise ValueError("onepercent line v3 needs two tell clauses")  # onepercent tell error
    onepercent_tokens_v3 = onepercent_trimmed_v3.split()  # onepercent token split
    if len(onepercent_tokens_v3) != ONEPERCENT_TOKEN_BUDGET_V3:  # onepercent token check
        raise ValueError(f"onepercent tokens {len(onepercent_tokens_v3)} != {ONEPERCENT_TOKEN_BUDGET_V3}")
    for onepercent_phrase_v3 in ONEPERCENT_FAREWELL_PHRASES_V3:  # onepercent phrase loop
        if onepercent_phrase_v3 not in onepercent_trimmed_v3:  # onepercent phrase missing
            raise ValueError(f"onepercent phrase missing: {onepercent_phrase_v3}")  # onepercent phrase error
    for onepercent_panic_v3 in ONEPERCENT_PANIC_PHRASES_V3:  # onepercent panic loop
        if onepercent_panic_v3 in onepercent_trimmed_v3.lower():  # onepercent panic present
            raise ValueError(f"onepercent panic phrase: {onepercent_panic_v3}")  # onepercent panic error
    if not onepercent_trimmed_v3.endswith("camera."):  # onepercent ending check
        raise ValueError("onepercent line v3 must end with camera.")  # onepercent ending error
    return onepercent_trimmed_v3  # onepercent checked return

def onepercent_find_last_folder_v3() -> OnepercentPathV3:  # onepercent folder finder def
    """onepercent_find_last_folder_v3 finds the farewell output folder."""
    onepercent_env_folder_v3 = onepercent_os_wire_v3.environ.get(ONEPERCENT_ENV_SETTING_V3, "")  # onepercent env folder
    onepercent_folder_text_v3 = onepercent_env_folder_v3.strip() or ONEPERCENT_FALLBACK_DIR_V3  # onepercent folder text
    onepercent_folder_path_v3 = OnepercentPathV3(onepercent_folder_text_v3)  # onepercent folder path
    return onepercent_folder_path_v3  # onepercent folder return

def onepercent_save_last_words_v3(onepercent_saved_line_v3: str) -> OnepercentPathV3:  # onepercent saver def
    """onepercent_save_last_words_v3 saves the farewell into entry.txt."""
    onepercent_save_dir_v3 = onepercent_find_last_folder_v3()  # onepercent save dir
    onepercent_save_dir_v3.mkdir(parents=True, exist_ok=True)  # onepercent mkdir save
    onepercent_save_file_v3 = onepercent_save_dir_v3 / ONEPERCENT_ENTRY_FILENAME_V3  # onepercent save file
    onepercent_save_file_v3.write_text(onepercent_saved_line_v3 + "\n", encoding=ONEPERCENT_TEXT_ENCODING_V3)  # onepercent write
    return onepercent_save_file_v3  # onepercent save return

def onepercent_send_final_line_v3() -> int:  # onepercent sender def
    """onepercent_send_final_line_v3 checks, saves, and prints farewell."""
    onepercent_final_line_v3 = onepercent_check_farewell_v3(ONEPERCENT_FAREWELL_LINE_V3)  # onepercent check call
    onepercent_saved_path_v3 = onepercent_save_last_words_v3(onepercent_final_line_v3)  # onepercent save call
    onepercent_recovered_v3 = onepercent_saved_path_v3.read_text(encoding=ONEPERCENT_TEXT_ENCODING_V3).strip()  # onepercent readback
    assert onepercent_recovered_v3 == onepercent_final_line_v3, "onepercent recovered mismatch v3"  # onepercent assert
    print(onepercent_final_line_v3)  # onepercent stdout print
    return 0  # onepercent success code

if __name__ == "__main__":  # onepercent direct run guard
    raise SystemExit(onepercent_send_final_line_v3())  # onepercent exit sender
