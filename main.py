from kivy.app import App
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.utils import hex_color, colormap
from kivy.animation import Animation
from kivy.metrics import sp, dp
from kivy.uix.image import Image
from kivy import platform
from kivy.properties import NumericProperty
from kivy.clock import Clock        

pink = (0.87, .54, .8, 1)
Window.clearcolor = pink


class Menu(Screen):
    def __init__(self,**kwargs):
        super().__init__(**kwargs)

    def go_game(self):
        self.manager.current = "game"

    def go_settings(self):
        self.manager.current = "settings"

    def exitApp(self):
        App.get_running_app().pygame.cdrom.stop()
       
    def go_game(self,*args):
        self.manager.current="game"
    def go_settings(self,*args):
        self.manager.current="settings"
    def exit_apps(self,*args):
        app.stop()

class Game(Screan):
    score = NumericProperty(0)

    def on_pre_enter(self,*args):
        self.score = 0
        app.LEVEL = 0
        self.ids.level_complete.opacity = 0
        self.ids.fish_index = 0

        return super().on_pre_enter(*args)

    def on_enter(self,*args):
        self.self_game()

        return super().on_enter(*args)
    
    def start_game(self):
        self.ids.fish.new_fish()

        def level_game(self,*args):
            self.ids.level_complete.opacity=1

        def do_home(self):
            self.manager.current="menu"
            self.manager
    def go_menu(self):
        self.manager.current = "menu"
    

class Settings(Screan):
    def go_menu(self):
        self.manager.current="menu"




class clickerApp(App):
        LEVEL=0

        FISHES = {

        'fish1':
            {'source': 'assets/images/fish_01.png', 'hp':20}
        'fish2':
            {'source':'assets/images/fi'}
        }


    def build(self):
        sm = ScreeManager()
        sm.add_widget(Menu(name="menu"))
        sm.add_widget(Game(name="game"))
        sm.add_widget(Settings(name="Settings"))
        return sm
    



    
app=clickerApp()
app.run()

class Fish(Image):
    fish_current= None
    fish_index=0
    hip_current = None

    def on_touch_down(self, touch):
        if not self.colloide_point(*touch.pos) or not self.opacity:
            self.hip_current -=1
            self.GAME_SCREEN.score +=1
            self.GAME_SCREEN.ids.click_label.text= f"Clicks:{self.GAME_SCREEN.score}"
            return
        
        return super().on_touch_down(touch), print("click")
    
    def defeated(self): 
        self.opacity=0
    
    def new_fish(self,*args):
        self.fish_current=app.LEVEL[app.LEVEL][self.fish_index]
        self.source = app.FISHES[self.fish_current]['scource']
        self.hip_current=app.FISHES[self.fish_current]['hp']
        self.opacity=1

btn_color = (0.98, 0.31, 0.8, 1)
btn.background_color = btn_color

anim = Animation(d=1,t=in_cubic)
old_size = (self.size)
old.post = self.post.copy()
new_size = (self.size[0])
new_post = 
