from gameLoop import SimpleTimer
from random import randint
from sprite import *

setTextColour((130, 95, 135))

print("♩★  𝐻𝑜𝓌 𝓉𝑜 𝓅𝓁𝒶𝓎!!:  ♘🐼")
print("ᴛʏᴘᴇ ᴏ ᴛᴏ ᴏᴘᴇɴ ᴛʜᴇ ꜱʜᴏᴘ")
print("ᴛʏᴘᴇ ᴄ ᴛᴏ ᴄʟᴏꜱᴇ ᴛʜᴇ ꜱʜᴏᴘ!")
print("ᴛʏᴘᴇ ᴍ ᴛᴏ ᴏᴘᴇɴ ᴛʜᴇ ᴍᴜꜱɪᴄ ᴛᴀʙ!")
print("ᴛʏᴘᴇ ꜱ ᴛᴏ ᴏᴘᴇɴ ᴛʜᴇ ɪɴ ɢᴀᴍᴇ ꜱʜᴏᴘ!")
print("ᴛʏᴘᴇ ᴇꜱᴄ ᴛᴏ ᴇxɪᴛ ᴏᴜᴛ ᴏꜰ ᴇɪᴛʜᴇʀ ᴛʜᴇ ᴍᴜꜱɪᴄ ᴛᴀʙ ᴏʀ ɪɴ ɢᴀᴍᴇ ꜱʜᴏᴘ!")
print("ᴛʏᴘᴇ ʀ ᴛᴏ ʀᴇꜱᴇᴛ ᴛʜᴇ ɢᴀᴍᴇ ᴘʀᴏɢʀᴇꜱꜱ!")
print("ᴄʟɪᴄᴋ ᴏɴ ᴛʜᴇ ʟᴇꜰᴛ ᴀʀʀᴏᴡ ᴛᴏ ꜱᴛᴀʀᴛ ᴛʜᴇ ɢᴀᴍᴇ")
print(" ᴀɴᴅ ᴏɴᴄᴇ ɪɴ ɢᴀᴍᴇ, ᴘʀᴇꜱꜱ ᴛʜᴇ ʀɪɢʜᴛ ᴀʀʀᴏᴡ ᴛᴏ ɢᴏ ᴛᴏ ʜᴏᴍᴇ!")
print("🍒 ⋆ 🍡  🎀  𝒞𝓇𝑒𝒹𝒾𝓉𝓈❣❣  🎀  🍡 ⋆ 🍒")
print("✴`  🎀  𝑀𝓊𝓈𝒾𝒸 𝒸𝓇𝑒𝒹𝒾𝓉𝓈  🎀  `✴:")
print("ʟᴀɢᴛʀᴀɪɴ ᴏʀɪɢɪɴᴀʟ: ɪɴᴀʙᴀᴋᴜᴍᴏʀɪ,ᴊᴜʟʏ 16ᴛʜ:2020 ᴘɪᴀɴᴏ ᴄᴏᴠᴇʀ:ᴍᴀʀᴀꜱʏ8,2024")
print("ɪᴅᴇᴀ 10 ᴏʀɪɢɪɴᴀʟ: ɢɪʙʀᴀɴ ᴀʟᴄᴏᴄᴇʀ, ᴊᴜʟʏ 9ᴛʜ 2022 ᴘɪᴀɴᴏ ᴄᴏᴠᴇʀ: ꜱᴜʀᴀ ᴍɪ(myself),2026")
print("愛して愛して愛して ᴏʀɪɢɪɴᴀʟ: ᴋɪᴋᴜᴏ,ꜱᴇᴘᴛᴇᴍʙᴇʀ 11ᴛʜ,2013")
print("ᴘɪᴀɴᴏ ᴄᴏᴠᴇʀ:ᴍᴀʀᴀꜱʏ8,ꜰᴇʙᴜᴀʀʏ, 2026")
print("ヒトガワリ ᴏʀɪɢɪɴᴀʟ: ᴋɪᴋᴜᴏʜᴀɴᴀ,ᴍᴀʏ 31ᴛʜ,2017 ᴘɪᴀɴᴏ ᴄᴏᴠᴇʀ:ʀᴇɪᴠᴀ ᴘɪᴀɴᴏ, 2023")
print("アイ・アイ・ア ᴏʀɪɢɪɴᴀʟ: ᴀᴅᴏ,ᴍᴀʀᴄʜ 16,2026 ᴘɪᴀɴᴏ ᴄᴏᴠᴇʀ:ᴏᴛᴀɴᴀᴘ, ᴍᴀʀᴄʜ 21ꜱᴛ, 2026")
print("ᴍᴇʀʀʏ ɢᴏ ʀᴏᴜɴᴅ ᴏꜰ ʟɪꜰᴇ ᴏʀɪɢɪɴᴀʟ: ᴊᴏᴇ ʜɪꜱᴀɪꜱʜɪ ,ɴᴏᴠᴇᴍʙᴇʀ 19,")
print("2004 ᴘɪᴀɴᴏ ᴄᴏᴠᴇʀ:ʙʟᴜᴇʀʀᴀ-ꜱᴀɪ, ꜰᴇʙᴜᴀʀʏ 1ꜱᴛ, 2025")
print("テトリス ᴏʀɪɢɪɴᴀʟ: ᴋᴀꜱᴀɴᴇ ᴛᴇᴛᴏ ,ɴᴏᴠᴇᴍʙᴇʀ 27,2024")
print("ᴘɪᴀɴᴏ ᴄᴏᴠᴇʀ:ʏᴏᴍɪɪ ᴘɪᴀɴᴏ よみぃ, ᴊᴀɴᴜᴀʀʏ 31ꜱᴛ, 2025")
print("ᴠᴀʟᴜᴇ ᴏʀɪɢɪɴᴀʟ: ᴀᴅᴏ ,ꜰᴇʙᴜʀᴀʀʏ 23ʀᴅ,2024 ")
print("ᴘɪᴀɴᴏ ᴄᴏᴠᴇʀ:ʀᴇɪᴠᴀ ᴘɪᴀɴᴏ, ᴊᴜʟʏ 3ʀᴅ, 2024")

setCanvasSize(500, 700)

IdeaTen_gamemusic = Sound("Idea 10 Cover.mp3")
IdeaTen_gamemusic.play()
IdeaTen_gamemusic.loop(True)

# Screens
mainscreen = Sprite("pixil-frame-0 (3).png", 0, 0, 500, 700)
Kitchen_screen = Sprite("pixil-frame-0 (26).png", 0, 0, 500, 700)

# UI sprites
Bird_messanger = Sprite("pixil-frame-0 (27).png", 100, 580, 50, 50)

# Fixed textbox: inside canvas, with text fitting inside
text_box_sprite = Sprite("pixil-frame-0 (28).png", 235, 465, 250, 170)
text_box_sprite.opacity = 0.7
Feedback_textbox = Sprite("Tab8.png", 35, 495, 190, 55)

Feedback_textbox.opacity = 0.75

well_done_box = Sprite("Tab8.png", 45, 140, 410, 360)
making_text_readable=Sprite("Tab8.png", 38,577,198,22)
making_text_readable.opacity = 0.75
goal_text= Sprite("Tab8.png", 160,520,164,170)
goal_text.opacity=0.75
# Game elements
egg_sprite = Sprite("pixil-frame-0 (14).png", 10, 370, 105, 105)
Milk_Sprite = Sprite("pixil-frame-0 (13).png", 160, 390, 60, 70)
Flour_Sprite = Sprite("pixil-frame-0 (12).png", 280, 380, 70, 70)

# Icing sprites overlap intentionally.
# The click logic checks the newest/top unlocked icing first.
PIcing_sprite = Sprite("pixil-frame-0 (15).png", 405, 380, 80, 80)
RIciing_Sprite = Sprite("pixil-frame-0 (17).png", 405, 380, 80, 80)
BIcing_sprite = Sprite("pixil-frame-0 (16).png", 405, 380, 80, 80)
GIcing_sprite = Sprite("pixil-frame-0 (22).png", 405, 380, 80, 80)
OIcing_sprite = Sprite("pixil-frame-0 (18).png", 405, 380, 80, 80)

# Cake result sprites
Orange_cake = Sprite("pixil-frame-0 (24).png", 70, 600, 100, 100)
Purple_cake = Sprite("pixil-frame-0 (21).png", 70, 600, 100, 100)
Red_cake = Sprite("pixil-frame-0 (23).png", 70, 600, 100, 100)
Blue_cake = Sprite("pixil-frame-0 (20).png",70, 600, 100, 100)
Green_cake = Sprite("pixil-frame-0 (19).png", 70, 600, 100, 100)

# Buttons
Shop_Button = Sprite("pixil-frame-0 (10).png", 30, 645, 80, 40)
Left_Arrow_Button = Sprite("pixil-frame-0 (8).png", 30, 10, 80, 40)
Right_Arrow_Button = Sprite("pixil-frame-0 (9).png", 390, 10, 80, 40)
Music_Button = Sprite("pixil-frame-0 (6).png", 30, 590, 80, 40)
OpenShop_Button = Sprite("pixil-frame-0 (4).png", 30, 65, 80, 40)
CloseShop_Button = Sprite("pixil-frame-0 (5).png", 30, 65, 80, 40)
MusicAndShop_TABBG = Sprite("pixil-frame-0 (2).png", 100, 75, 300, 440)

BlackoutScreen_BG = Sprite("pixil-frame-0 (11).png", 0, 0, 500, 700)
BlackoutScreen_BG.opacity = 0.5

Playable_songs_TABS1 = Sprite("pixil-frame-0 (1).png", 106, 435, 292, 50)
Playable_songs_TABS2 = Sprite("Tab1.png", 106, 380, 292, 50)
Playable_songs_TABS3 = Sprite("Tab3.png", 106, 325, 292, 50)
Playable_songs_TABS4 = Sprite("Tab4.png", 106, 270, 292, 50)
Playable_songs_TABS5 = Sprite("Tab5.png", 106, 215, 292, 50)
Playable_songs_TABS6 = Sprite("Tab6.png", 106, 160, 292, 50)
Playable_songs_TABS7 = Sprite("Tab7.png", 106, 105, 292, 50)

# Music
Lagtrain_gamemusic = Sound("ラグトレインLagtrainを弾いてみたピアノ.mp3")
Hitogawari_gamemusic = Sound("KikuoHana - Hitogawari (ヒトガワリ) Piano Cover.mp3")
AiAiA_gamemusic = Sound("Adoアイアイア(piano cover.).mp3")
AshiteAshiteAshite_gamemusic = Sound("愛して愛して愛してLove me, Love me, Love meを弾いてみたピアノ.mp3")
MerryGoRoundOfLife_gamemusic = Sound("Merry Go Round of Life (Out of Tune).mp3")
Tetoris_gamemusic = Sound("ピアノテトリス重音テトを弾いてみたbyよみぃTetoris Kasaneteto Piano Cover..mp3")
Value_gamemusic = Sound("Ado - Value Piano Cover.mp3")
Yay_You_unlocked_new_icing_or_won = Sound("cherry blossom failing - 3M Life Music.mp3")
Free_ado_scream_for_failing = Sound("Screen Recording 2026-04-28 143142.mp3")

# Current music tracker
# This lets the game know which background song to pause and resume.
current_music = IdeaTen_gamemusic

# Wrong-click fail sound system
fail_sound_playing = False
fail_sound_timer = 0
success_sound_playing = False
success_sound_timer = 0

# Adjust this to match the length of your scream/success sound.
# 60 frames = around 1 second.
# 180 frames = around 3 seconds.
FAIL_SOUND_TIME = 180
SUCCESS_SOUND_TIME = 300
timer = SimpleTimer(60)

# Overlay controls
ingameshop_open = False
shop_open = False
tab_open = False
mouse_was_down = False

# Scene control
scene = "main"

# Memory / order variables
# memory_number means how many cakes are needed this round.
memory_number = 0
click_count = 0
rounds_completed = 0
cakes_made_this_round = 0

# Random difficulty starts from 1 to 5 cakes.
min_random = 1
max_random = 5

# Recipe counts
egg_count = 0
milk_count = 0
flour_count = 0
icing_count = 0

# Sequence learning system
# 0 = egg, 1 = milk, 2 = flour, 3 = icing
recipe_step = 0

selected_icing = ""
final_cake = ""
cake_finished = False
cake_display_timer = 0

# Text disappearing system
show_task_text = True
task_text_timer = 0
TASK_TEXT_TIME = 180

# Feedback system
feedback_message = ""
feedback_timer = 0
FEEDBACK_TIME = 90

# Unlock feedback system
unlock_message = ""
unlock_timer = 0
UNLOCK_TIME = 180

# Icing unlocks
red_unlocked = False
blue_unlocked = False
green_unlocked = False
orange_unlocked = False

# These stop unlock messages repeating every frame.
red_unlock_message_shown = False
blue_unlock_message_shown = False
green_unlock_message_shown = False
orange_unlock_message_shown = False

# Game complete popup system
game_complete_popup = False
game_complete_popup_timer = 0
game_complete_message_shown = False
GAME_COMPLETE_POPUP_TIME = 480


# This list stores unlock requirements and is used in the shop.
icing_unlock_info = [
    ["Purple", 0],
    ["Red", 5],
    ["Blue", 10],
    ["Green", 15],
    ["Orange", 20]
]


def clicked_on(sprite):
    mx = mouseX
    my = mouseY
    return (mx >= sprite.x and mx <= sprite.x + sprite.width and
            my >= sprite.y and my <= sprite.y + sprite.height)


def set_feedback(message):
    global feedback_message, feedback_timer
    feedback_message = message
    feedback_timer = FEEDBACK_TIME


def set_unlock_message(message):
    global unlock_message, unlock_timer
    unlock_message = message
    unlock_timer = UNLOCK_TIME


def pause_current_music():
    global current_music

    if current_music != None:
        current_music.pause()


def resume_current_music():
    global current_music

    if current_music != None:
        current_music.play()
        current_music.loop(True)


def play_fail_sound_once():
    global fail_sound_playing, fail_sound_timer

    # This stops the scream from repeating or overlapping itself.
    if not fail_sound_playing:
        fail_sound_playing = True
        fail_sound_timer = 0

        pause_current_music()

        Free_ado_scream_for_failing.play()
        Free_ado_scream_for_failing.loop(False)


def play_success_sound_once():
    global success_sound_playing, success_sound_timer

    # This stops the success sound from repeating or overlapping itself.
    if not success_sound_playing:
        success_sound_playing = True
        success_sound_timer = 0

        pause_current_music()

        Yay_You_unlocked_new_icing_or_won.play()
        Yay_You_unlocked_new_icing_or_won.loop(False)
        


def update_icing_unlocks():
    global red_unlocked, blue_unlocked, green_unlocked, orange_unlocked
    global red_unlock_message_shown, blue_unlock_message_shown
    global green_unlock_message_shown, orange_unlock_message_shown
    global game_complete_popup, game_complete_popup_timer, game_complete_message_shown

    red_unlocked = rounds_completed >= 5
    blue_unlocked = rounds_completed >= 10
    green_unlocked = rounds_completed >= 15
    orange_unlocked = rounds_completed >= 20

    if red_unlocked and not red_unlock_message_shown:
        set_unlock_message("New topping unlocked: Red icing!")
        red_unlock_message_shown = True
        play_success_sound_once()
        
        

    if blue_unlocked and not blue_unlock_message_shown:
        set_unlock_message("New topping unlocked: Blue icing!")
        blue_unlock_message_shown = True
        play_success_sound_once()
       


    if green_unlocked and not green_unlock_message_shown:
        set_unlock_message("New topping unlocked: Green icing!")
        green_unlock_message_shown = True
        play_success_sound_once()
        


    if orange_unlocked and not orange_unlock_message_shown:
        set_unlock_message("New topping unlocked: Orange icing!")
        orange_unlock_message_shown = True
        play_success_sound_once()


    if orange_unlocked and not game_complete_message_shown:
        game_complete_popup = True
        game_complete_popup_timer = 0
        game_complete_message_shown = True
        
       



def reset_current_cake():
    global click_count
    global egg_count, milk_count, flour_count, icing_count
    global selected_icing, final_cake, cake_finished, cake_display_timer
    global show_task_text, task_text_timer, recipe_step

    click_count = 0

    egg_count = 0
    milk_count = 0
    flour_count = 0
    icing_count = 0

    recipe_step = 0

    selected_icing = ""
    final_cake = ""
    cake_finished = False
    cake_display_timer = 0

    show_task_text = True
    task_text_timer = 0


def start_memory_round():
    global memory_number, cakes_made_this_round

    memory_number = randint(min_random, max_random)
    cakes_made_this_round = 0

    reset_current_cake()
    set_feedback("New memory task started!")


def reset_whole_game():
    global scene, rounds_completed, cakes_made_this_round, memory_number
    global min_random, max_random
    global red_unlocked, blue_unlocked, green_unlocked, orange_unlocked
    global red_unlock_message_shown, blue_unlock_message_shown
    global green_unlock_message_shown, orange_unlock_message_shown
    global game_complete_popup, game_complete_popup_timer, game_complete_message_shown
    global tab_open, ingameshop_open, shop_open
    global fail_sound_playing, fail_sound_timer
    global success_sound_playing, success_sound_timer

    scene = "main"

    rounds_completed = 0
    cakes_made_this_round = 0
    memory_number = 0

    min_random = 1
    max_random = 5

    red_unlocked = False
    blue_unlocked = False
    green_unlocked = False
    orange_unlocked = False

    red_unlock_message_shown = False
    blue_unlock_message_shown = False
    green_unlock_message_shown = False
    orange_unlock_message_shown = False

    game_complete_popup = False
    game_complete_popup_timer = 0
    game_complete_message_shown = False

    tab_open = False
    ingameshop_open = False
    shop_open = False

    fail_sound_playing = False
    fail_sound_timer = 0
    success_sound_playing = False
    success_sound_timer = 0
    Free_ado_scream_for_failing.stop()
    Yay_You_unlocked_new_icing_or_won.stop()
    resume_current_music()

    reset_current_cake()
    set_feedback("Progress reset!")


def draw_main_educational_text():
    goal_text.draw()
    learning_goal_title = TextSprite("Learning Goal:", 195, 585, 16)
    learning_goal_1 = TextSprite("Practise memory, counting,", 165, 570, 12)
    learning_goal_2 = TextSprite("and sequencing by following",165, 550, 12)
    learning_goal_3 = TextSprite("multi-step recipe instructions.", 165, 530, 12)

    how_to_play_1 = TextSprite("How to Play:", 200, 665, 16)
    how_to_play_2 = TextSprite("Remember the cake target.",168, 645, 12)
    how_to_play_3 = TextSprite("Follow Egg, Milk, Flour, Icing.", 165, 628, 12)
    how_to_play_4 = TextSprite("Press R to reset progress.", 175, 610, 12)

    learning_goal_title.setColour(225, 225, 225)
    learning_goal_1.setColour(225, 225, 225)
    learning_goal_2.setColour(225, 225, 225)
    learning_goal_3.setColour(225, 225, 225)

    how_to_play_1.setColour(225, 225, 225)
    how_to_play_2.setColour(225, 225, 225)
    how_to_play_3.setColour(225, 225, 225)
    how_to_play_4.setColour(225, 225, 225)

    learning_goal_title.draw()
    learning_goal_1.draw()
    learning_goal_2.draw()
    learning_goal_3.draw()

    how_to_play_1.draw()
    how_to_play_2.draw()
    how_to_play_3.draw()
    how_to_play_4.draw()


def get_next_step_text():
    if recipe_step == 0:
        return "Next: Egg"
    elif recipe_step == 1:
        return "Next: Milk"
    elif recipe_step == 2:
        return "Next: Flour"
    elif recipe_step == 3:
        return "Next: Icing"
    return "Cake ready!"


def draw_kitchen_textbox():
    text_box_sprite.draw()

    # These values keep all text inside the textbox.
   

    line1 = TextSprite("Task: " + str(cakes_made_this_round) + "/" + str(memory_number) + " cakes", 245, 540, 10)

    if show_task_text:
        line2 = TextSprite("Sequence:", 245, 590 , 10)
        line3 = TextSprite("Egg > Milk > Flour", 246, 580 , 9)
        line4 = TextSprite("> Icing", 320, 580, 9)
        line5 = TextSprite(get_next_step_text(), 245, 570, 10)
        line6 = TextSprite("Icing: ", 245, 560, 9)
        line8 = TextSprite(selected_icing,245,550,9)
        line2.setColour(0, 0, 0)
        line3.setColour(0, 0, 0)
        line4.setColour(0, 0, 0)
        line5.setColour(0, 0, 0)
        line6.setColour(0, 0, 0)
        line8.setColour(0, 0, 0)
        line2.draw()
        line3.draw()
        line4.draw()
        line5.draw()
        line6.draw()
        line8.draw()
    line7 = TextSprite("Rounds: " + str(rounds_completed), 245, 600, 9)

    if rounds_completed < 5:
        unlock_text = "Next: Red at 5"
    elif rounds_completed < 10:
        unlock_text = "Next: Blue at 10"
    elif rounds_completed < 15:
        unlock_text = "Next: Green at 15"
    elif rounds_completed < 20:
        unlock_text = "Next: Orange at 20"
    else:
        unlock_text = "All toppings unlocked!"

    line8 = TextSprite(unlock_text, 245,610, 9)

    line1.setColour(0, 0, 0)
    line7.setColour(0, 0, 0)
    line8.setColour(0, 0, 0)

    line1.draw()
    line7.draw()
    line8.draw()


def draw_feedback():
    global feedback_timer

    if feedback_timer > 0:
        Feedback_textbox.draw()

        # Draw the feedback text ON TOP of the textbox
        feedback_text = TextSprite(feedback_message, Feedback_textbox.x + 11, Feedback_textbox.y + 24, 11)
        feedback_text.setColour(225, 225,225)
        feedback_text.draw()

        feedback_timer = feedback_timer - 1

def draw_unlock_feedback():
    global unlock_timer

    if unlock_timer > 0:
        unlock_text = TextSprite(unlock_message, 75, 490, 15)
        unlock_text.setColour(255, 255, 255)
        unlock_text.draw()
        unlock_timer = unlock_timer - 1


def draw_game_complete_popup():
    IdeaTen_gamemusic.stop()
    AiAiA_gamemusic.stop()
    Lagtrain_gamemusic.stop()
    Hitogawari_gamemusic.stop()
    AshiteAshiteAshite_gamemusic.stop()
    Tetoris_gamemusic.stop()
    MerryGoRoundOfLife_gamemusic.stop()
    Value_gamemusic.stop()
    Yay_You_unlocked_new_icing_or_won.play()
    Yay_You_unlocked_new_icing_or_won.loop(True)

    BlackoutScreen_BG.draw()
    well_done_box.draw()

    line1 = TextSprite("𝓦𝓔𝓛𝓛 𝓓𝓞𝓝𝓔!", 180, 400, 15)
    line2 = TextSprite("𝓨𝓞𝓤'𝓥𝓔 𝓤𝓝𝓛𝓞𝓒𝓚𝓔𝓓", 160, 375, 15)
    line3 = TextSprite("𝓐𝓛𝓛 𝓘𝓒𝓘𝓝𝓖𝓢 / 𝓣𝓞𝓟𝓟𝓘𝓝𝓖𝓢,", 140, 350, 15)
    line4 = TextSprite("𝓦𝓗𝓘𝓒𝓗 𝓜𝓔𝓐𝓝𝓢", 182, 330, 15)
    line5 = TextSprite("𝓨𝓞𝓤'𝓥𝓔 𝓒𝓞𝓜𝓟𝓛𝓔𝓣𝓔𝓓", 160, 310, 15)
    line6 = TextSprite("𝓣𝓗𝓘𝓢 𝓖𝓐𝓜𝓔!", 185, 295, 15)
    line7 = TextSprite("─── ⋆⋅☆⋅⋆ ─── ୧ ‧₊˚꒰ 🍡 ꒱ ⋅ ☆ ˖° ─── ⋆⋅☆⋅⋆ ─── ", 68, 255, 16)
    line8 = TextSprite("𝓣𝓗𝓔 𝓒𝓡𝓔𝓐𝓣𝓞𝓡", 170, 220, 20)
    line9 = TextSprite("𝓗𝓞𝓟𝓔𝓢 𝓨𝓞𝓤'𝓥𝓔 𝓗𝓐𝓓 𝓕𝓤𝓝 𝓟𝓛𝓐𝓨𝓘𝓝𝓖!!", 58, 192, 19)
    line10 = TextSprite("𝕽𝖊𝖙𝖚𝖗𝖓𝖎𝖓𝖌 𝖙𝖔 𝖒𝖆𝖎𝖓 𝖘𝖈𝖗𝖊𝖊𝖓..", 140, 445, 20)

    line1.setColour(225, 225, 225)
    line2.setColour(225, 225, 225)
    line3.setColour(225, 225, 225)
    line4.setColour(225, 225, 225)
    line5.setColour(225, 225, 225)
    line6.setColour(225, 225, 225)
    line7.setColour(225, 225, 225)
    line8.setColour(225, 225, 225)
    line9.setColour(225, 225, 225)
    line10.setColour(225, 225, 225)

    line1.draw()
    line2.draw()
    line3.draw()
    line4.draw()
    line5.draw()
    line6.draw()
    line7.draw()
    line8.draw()
    line9.draw()
    line10.draw()


def draw_final_cake():
    if final_cake == "Purple":
        Purple_cake.draw()
    elif final_cake == "Red":
        Red_cake.draw()
    elif final_cake == "Blue":
        Blue_cake.draw()
    elif final_cake == "Green":
        Green_cake.draw()
    elif final_cake == "Orange":
        Orange_cake.draw()


def draw_available_icings():
    PIcing_sprite.draw()

    if red_unlocked:
        RIciing_Sprite.draw()

    if blue_unlocked:
        BIcing_sprite.draw()

    if green_unlocked:
        GIcing_sprite.draw()

    if orange_unlocked:
        OIcing_sprite.draw()


def draw_shop_text():
    shop_title = TextSprite("Icing Shop", 205, 470, 18)
    shop_help = TextSprite("Complete recipe rounds to unlock toppings!", 115, 450, 11)

    shop_title.setColour(255, 255, 255)
    shop_help.setColour(255, 255, 255)

    shop_title.draw()
    shop_help.draw()

    y_pos = 420

    for icing_info in icing_unlock_info:
        icing_name = icing_info[0]
        required_rounds = icing_info[1]

        if rounds_completed >= required_rounds:
            status_text = icing_name + ": Unlocked"
        else:
            status_text = icing_name + ": Locked until " + str(required_rounds) + " rounds"

        status_sprite = TextSprite(status_text, 145, y_pos, 13)
        status_sprite.setColour(255, 255, 255)
        status_sprite.draw()

        y_pos = y_pos - 30


def handle_recipe_clicks():
    global egg_count, milk_count, flour_count, icing_count
    global click_count, recipe_step, selected_icing

    # Step 0: player must click egg first.
    if clicked_on(egg_sprite):
        if recipe_step == 0:
            egg_count = 1
            click_count = click_count + 1
            recipe_step = 1
            set_feedback("Correct: egg first!")
        else:
            set_feedback("Try again! Follow the sequence.")
            play_fail_sound_once()
        return

    # Step 1: player must click milk second.
    if clicked_on(Milk_Sprite):
        if recipe_step == 1:
            milk_count = 1
            click_count = click_count + 1
            recipe_step = 2
            set_feedback("Correct: milk next!")
        else:
            set_feedback("Try again! Follow the sequence.")
            play_fail_sound_once()
        return

    # Step 2: player must click flour third.
    if clicked_on(Flour_Sprite):
        if recipe_step == 2:
            flour_count = 1
            click_count = click_count + 1
            recipe_step = 3
            set_feedback("Correct: flour next!")
        else:
            set_feedback("Try again! Follow the sequence.")
            play_fail_sound_once()
        return

    # Step 3: player must click an unlocked icing last.
    if recipe_step == 3 and icing_count < 1:

        if orange_unlocked and clicked_on(OIcing_sprite):
            icing_count = 1
            selected_icing = "Orange"
            click_count = click_count + 1
            recipe_step = 4
            set_feedback("Orange icing added!")

        elif green_unlocked and clicked_on(GIcing_sprite):
            icing_count = 1
            selected_icing = "Green"
            click_count = click_count + 1
            recipe_step = 4
            set_feedback("Green icing added!")

        elif blue_unlocked and clicked_on(BIcing_sprite):
            icing_count = 1
            selected_icing = "Blue"
            click_count = click_count + 1
            recipe_step = 4
            set_feedback("Blue icing added!")

        elif red_unlocked and clicked_on(RIciing_Sprite):
            icing_count = 1
            selected_icing = "Red"
            click_count = click_count + 1
            recipe_step = 4
            set_feedback("Red icing added!")

        elif clicked_on(PIcing_sprite):
            icing_count = 1
            selected_icing = "Purple"
            click_count = click_count + 1
            recipe_step = 4
            set_feedback("Purple icing added!")

        return

    # If the player clicks icing before reaching step 3.
    if clicked_on(PIcing_sprite) or clicked_on(RIciing_Sprite) or clicked_on(BIcing_sprite) or clicked_on(GIcing_sprite) or clicked_on(OIcing_sprite):
        set_feedback("Icing goes last! Follow the sequence.")
        play_fail_sound_once()


def stop_all_music():
    IdeaTen_gamemusic.stop()
    Lagtrain_gamemusic.stop()
    Hitogawari_gamemusic.stop()
    AiAiA_gamemusic.stop()
    AshiteAshiteAshite_gamemusic.stop()
    MerryGoRoundOfLife_gamemusic.stop()
    Tetoris_gamemusic.stop()
    Value_gamemusic.stop()


while True:
    update_icing_unlocks()

    # Fail sound timer.
    # While this is active, the scream sound plays and the music stays paused.
    if fail_sound_playing:
        fail_sound_timer = fail_sound_timer + 1

        if fail_sound_timer > FAIL_SOUND_TIME:
            fail_sound_playing = False
            fail_sound_timer = 0
            Free_ado_scream_for_failing.stop()
            resume_current_music()

    # Success sound timer.
    # While this is active, the success sound plays and the music stays paused.
    if success_sound_playing:
        success_sound_timer = success_sound_timer + 1

        if success_sound_timer > SUCCESS_SOUND_TIME:
            success_sound_playing = False
            success_sound_timer = 0
            Yay_You_unlocked_new_icing_or_won.stop()
            resume_current_music()

    if isKeyPressed(KEY_R):
        reset_whole_game()

    if isKeyPressed(KEY_O):
        shop_open = True

    if isKeyPressed(KEY_C):
        shop_open = False

    if isKeyPressed(KEY_M):
        tab_open = True

    if isKeyPressed(KEY_ESC):
        tab_open = False
        ingameshop_open = False

    if isKeyPressed(KEY_S):
        ingameshop_open = True

    mouse_down = mouseIsPressed

    # MAIN SCREEN
    if scene == "main":
        mainscreen.draw()
        Shop_Button.draw()
        Bird_messanger.draw()
        Left_Arrow_Button.draw()
        Right_Arrow_Button.draw()
        Music_Button.draw()

        if shop_open:
            CloseShop_Button.draw()
        else:
            OpenShop_Button.draw()

        draw_main_educational_text()
        draw_feedback()

        if mouse_down and not mouse_was_down:
            if clicked_on(Left_Arrow_Button):
                scene = "kitchen"
                start_memory_round()

    # KITCHEN SCREEN / ACTUAL GAME
    elif scene == "kitchen":
        Kitchen_screen.draw()
        Right_Arrow_Button.draw()

        egg_sprite.draw()
        Milk_Sprite.draw()
        Flour_Sprite.draw()

        draw_available_icings()
        draw_final_cake()

        if mouse_down and not mouse_was_down:

            if clicked_on(Right_Arrow_Button):
                scene = "main"

            elif not cake_finished:
                handle_recipe_clicks()

        # Check if one cake is complete.
        if egg_count == 1 and milk_count == 1 and flour_count == 1 and icing_count == 1:
            if not cake_finished:
                final_cake = selected_icing
                cake_finished = True
                cake_display_timer = 0
                cakes_made_this_round = cakes_made_this_round + 1

                show_task_text = True
                task_text_timer = 0

        # Display completed cake briefly.
        if cake_finished:
            cake_display_timer = cake_display_timer + 1
            making_text_readable.draw()
            done_text = TextSprite("Good memory! Sequence complete!", 40, 580, 12)
            done_text.setColour(255, 255, 255)
            done_text.draw()

            if cake_display_timer > 90:

                # If enough cakes have been made the round is complete.
                if cakes_made_this_round >= memory_number:
                    rounds_completed = rounds_completed + 1

                    set_feedback("Round complete! New memory task!")
                    update_icing_unlocks()

                    # After 5 completed rounds, cake targets become harder: 3 to 5.
                    if rounds_completed >= 5:
                        min_random = 3
                        max_random = 5

                    start_memory_round()

                else:
                    reset_current_cake()
                    set_feedback("Next cake: remember the sequence!")

        # Hide task text after 3 seconds.
        if show_task_text:
            task_text_timer = task_text_timer + 1

            if task_text_timer > TASK_TEXT_TIME:
                show_task_text = False

        draw_feedback()
        draw_unlock_feedback()
        draw_kitchen_textbox()

    # IN-GAME SHOP TAB
    if ingameshop_open:
        BlackoutScreen_BG.draw()
        MusicAndShop_TABBG.draw()
        draw_shop_text()

    # MUSIC TAB
    if tab_open:
        BlackoutScreen_BG.draw()
        MusicAndShop_TABBG.draw()
        Playable_songs_TABS1.draw()
        Playable_songs_TABS2.draw()
        Playable_songs_TABS3.draw()
        Playable_songs_TABS4.draw()
        Playable_songs_TABS5.draw()
        Playable_songs_TABS6.draw()
        Playable_songs_TABS7.draw()

        title1 = TextSprite("Music choices!", 197, 487, 15)
        line1 = TextSprite("ラグトレイン, PIANO COVER -INABAKUMORI", 112, 448, 10)
        line2 = TextSprite("ヒトガワリ, PIANO COVER -KikuoHana", 112, 393, 15)
        line3 = TextSprite("アイアイア, PIANO COVER -ADO", 112, 338, 15)
        line4 = TextSprite("愛して愛して愛して -Kikuo", 112, 283, 15)
        line5 = TextSprite("Merry Go Round of Life, PIANO COVER -Joe Hisaishi", 112, 228, 10)
        line6 = TextSprite("テトリス, PIANO COVER -TETO", 112, 173, 15)
        line7 = TextSprite("Value, PIANO COVER -ADO", 112, 118, 15)

        title1.setColour(255, 255, 255)
        line1.setColour(255, 255, 255)
        line2.setColour(255, 255, 255)
        line3.setColour(255, 255, 255)
        line4.setColour(255, 255, 255)
        line5.setColour(255, 255, 255)
        line6.setColour(255, 255, 255)
        line7.setColour(255, 255, 255)

        title1.draw()
        line1.draw()
        line2.draw()
        line3.draw()
        line4.draw()
        line5.draw()
        line6.draw()
        line7.draw()

        if mouse_down and not mouse_was_down:
            if clicked_on(Playable_songs_TABS1):
                stop_all_music()
                current_music = Lagtrain_gamemusic
                current_music.play()
                current_music.loop(True)

            elif clicked_on(Playable_songs_TABS2):
                stop_all_music()
                current_music = Hitogawari_gamemusic
                current_music.play()
                current_music.loop(True)

            elif clicked_on(Playable_songs_TABS3):
                stop_all_music()
                current_music = AiAiA_gamemusic
                current_music.play()
                current_music.loop(True)

            elif clicked_on(Playable_songs_TABS4):
                stop_all_music()
                current_music = AshiteAshiteAshite_gamemusic
                current_music.play()
                current_music.loop(True)

            elif clicked_on(Playable_songs_TABS5):
                stop_all_music()
                current_music = MerryGoRoundOfLife_gamemusic
                current_music.play()
                current_music.loop(True)

            elif clicked_on(Playable_songs_TABS6):
                stop_all_music()
                current_music = Tetoris_gamemusic
                current_music.play()
                current_music.loop(True)

            elif clicked_on(Playable_songs_TABS7):
                stop_all_music()
                current_music = Value_gamemusic
                current_music.play()
                current_music.loop(True)

    # GAME COMPLETE POPUP
    # Drawn last so it appears above all gameplay and tabs.
    if game_complete_popup:
        draw_game_complete_popup()

        game_complete_popup_timer = game_complete_popup_timer + 1

        if game_complete_popup_timer > GAME_COMPLETE_POPUP_TIME:
            game_complete_popup = False
            scene = "main"
            tab_open = False
            ingameshop_open = False
            shop_open = False

    mouse_was_down = mouse_down
    timer.tick()
