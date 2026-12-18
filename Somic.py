#SOMIK

import json
import matplotlib.pyplot as plt
import numpy as np
import math
import scipy as sp
from scipy.optimize import curve_fit
from time import *
from random import randint
from kivy.app import App
from kivy.graphics import *
from kivy.core.window import Window
from kivy.config import Config
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.base import runTouchApp
from kivy.uix.button import Button
from kivy.uix.checkbox import CheckBox
from kivy.uix.image import Image
from kivy.cache import Cache
from kivy.uix.label import Label
from kivy.uix.progressbar import ProgressBar
from kivy.uix.slider import Slider
from kivy.uix.switch import Switch
from kivy.uix.textinput import TextInput
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.video import Video
from kivy.uix.dropdown import DropDown
from kivy.uix.popup import Popup
from kivy.uix.screenmanager import Screen,ScreenManager
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.filechooser import FileChooserListView
from kivy.properties import *
import os

z_dict={}
z_n_btn_dict=[]
z_sh_btn_dict=[]
z_teg_dict={}
z_a_teg_dict=[]
z_sh_teg_dict=[]

#функции
def kx(x, k):
    return k * x

def x_(x, a, b):
    return a * x + b

def x2(x, a, b, c):
    return a * x ** 2 + b * x + c

def x3(x, a, b, c, d):
    return a * x ** 3 + b * x ** 2 + c * x + d

def x4(x, a, b, c, d, e):
    return a * x ** 4 + b * x ** 3 + c * x ** 2 + d * x + e

def ex(x, a):
    return a * math.e ** x

def sup_ex(x, a, b):
    return math.e ** (a * x + b)

def lnx(x, a, b):
    return a * np.log(x) + b

def sup_lnx(x, a, b, c):
    if b == 1:
        return 1000000000
    return a * np.log(x) / np.log(b) + c

def divx(x, a, b):
    try:
        return 1 / (a * x + b)
    except:
        return 1000000000


class ScrButton(Button):
    def __init__(self,screen,direction="right",goal="main",**kwargs):
        super().__init__(**kwargs)
        self.screen = screen
        self.direction = direction
        self.goal = goal
    def on_press(self,**kwargs):
        self.screen.manager.transition.direction = self.direction
        self.screen.manager.current = self.goal

    

#Главный экран
def redraw(self, args):
    self.bg_rect.size = self.size
    self.bg_rect.pos = self.pos
sm = ScreenManager()
main_scr=Screen(name="main")
with main_scr.canvas:
    main_scr.bg_rect = Rectangle(source="snow.jpg", pos=main_scr.pos, size=main_scr.size)
main_scr.bind(pos=redraw, size=redraw)

main_hl=BoxLayout(orientation="vertical")
main_vl1=BoxLayout(orientation="horizontal",size_hint=(1,.08))
main_vl2=BoxLayout(orientation="horizontal",size_hint=(1,.72))
main_vl3=BoxLayout(orientation="horizontal",size_hint=(1,.08))
main_hl1=BoxLayout(orientation="vertical",size_hint=(.2,1))
main_hl2=BoxLayout(orientation="vertical",size_hint=(.2,1))

count_btn=ScrButton(main_scr,goal="count",direction="down",text="Калькулятор",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF",size_hint=(.06,1))
m_l6=Label(size_hint=(.05,1))
main_vl1.add_widget(m_l6)
main_vl1.add_widget(count_btn)
m_l7=Label(size_hint=(.78,1))
main_vl1.add_widget(m_l7)
set_btn=ScrButton(main_scr,goal="set",direction="down",text="Настройки",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF",size_hint=(.06,1))
main_vl1.add_widget(set_btn)
m_l8=Label(size_hint=(.05,1))
main_vl1.add_widget(m_l8)
m_l9=Label(size_hint=(1,.04))
main_hl.add_widget(m_l9)
main_hl.add_widget(main_vl1)
zagraph_btn=ScrButton(main_scr,goal="zam",text="Заметки",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF",size_hint=(1,.08))
main_hl1.add_widget(zagraph_btn)
m_l12=Label(size_hint=(1,.08))
main_hl1.add_widget(m_l12)
graph_btn=ScrButton(main_scr,goal="graph",direction="left",text="Графики",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF",size_hint=(1,.08))
main_hl2.add_widget(graph_btn)
m_l18=Label(size_hint=(1,.08))
main_hl2.add_widget(m_l18)
m_l1=Label(size_hint=(.15,1))
main_vl2.add_widget(m_l1)
main_vl2.add_widget(main_hl1)
m_l2=Label(size_hint=(.3,1))
main_vl2.add_widget(m_l2)
main_vl2.add_widget(main_hl2)
m_l3=Label(size_hint=(.15,1))
main_vl2.add_widget(m_l3)
m_l10=Label(size_hint=(1,.04))
main_hl.add_widget(m_l10)
main_hl.add_widget(main_vl2)
somic_btn=ScrButton(main_scr,goal="Somic",direction="up",text="Somik",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF",size_hint=(.24,1))
m_l4=Label(size_hint=(.38,1))
main_vl3.add_widget(m_l4)
main_vl3.add_widget(somic_btn)
m_l5=Label(size_hint=(.38,1))
main_vl3.add_widget(m_l5)
main_hl.add_widget(main_vl3)
m_l11=Label(size_hint=(1,.04))
main_hl.add_widget(m_l11)
main_scr.add_widget(main_hl)
sm.add_widget(main_scr)

som_scr=Screen(name="Somic")
som_hl=BoxLayout(orientation="vertical")
som_scr_back=ScrButton(som_scr,direction="down",text="",markup=True,background_normal="somic.jpg",background_color="#4455CC",color="#CCFFFF",size_hint=(0.8,.8))
#som_img = Image(source='somic.jpg')
#som_scr_back.add_widget(som_img)
#som_hl.add_widget(som_scr_back)
som_scr.add_widget(som_scr_back)
sm.add_widget(som_scr)

#Заметки
z_scr=Screen(name="zam")
z_scr.b=(.57,.5,.99,.1)
btn_b=(.3,.6,.8,.1)
Window.clearcolor=z_scr.b
z_vl=BoxLayout(orientation="horizontal",spacing="4dp")
z_hl1=BoxLayout(orientation="vertical",size_hint=(.25,1),spacing="1dp")
z_scr_back=ScrButton(z_scr,direction="down",text="На главный экран",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF",size_hint=(1,.04))
z_hl1.add_widget(z_scr_back)
z_d_t_sh=Button(text="Показать список тегов",size_hint=(1,.04),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_hl1.add_widget(z_d_t_sh)
z_d_t=DropDown(max_height="528sp")
z_t_pass=Label(size_hint=(1,.92),color="#CCFFFF")
z_hl1.add_widget(z_t_pass)

z_hl2=BoxLayout(orientation="vertical",spacing="1dp")
z_vl1=BoxLayout(orientation="horizontal",size_hint=(1,.04),spacing="1dp")
d=DropDown(max_height="528sp")
z_a_z=Button(text="Создать заметку",size_hint=(1,.04),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_a_z.dis=0
z_l_ch=Label(text="Выберите заметку",size_hint=(1,.04),color="#CCFFFF")
z_d_z=Button(text="Удалить заметку",size_hint=(1,.04),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_hl2.add_widget(z_a_z)
z_hl2.add_widget(z_d_z)
z_d_b=Button(text="Показать список заметок",size_hint=(1,.05),pos_hint = {'y': 0.9},height="64sp",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_hl2.add_widget(z_d_b)
z_pass=Label(size_hint=(1,.75),color="#CCFFFF")
z_hl2.add_widget(z_pass)
z_f_i=TextInput(text="Введите текст/тег",multiline=False,size_hint=(1,.04),background_color="#CCFFFF",foreground_color="#4455CC")
z_hl2.add_widget(z_f_i)
z_f_txt_b=Button(text="Искать заметку",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_d_f_b=Button(text="Сбросить поиск",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_vl1.add_widget(z_f_txt_b)
z_vl1.add_widget(z_d_f_b)
z_hl2.add_widget(z_vl1)
z_f_tg_b=Button(text="Искать заметку по тегу",size_hint=(1,.04),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_hl2.add_widget(z_f_tg_b)
z_p = Popup(title='Создать заметку',size_hint=(.5, .2),pos_hint={"x":0.25,"y":0.4},auto_dismiss=False,background="",background_color="#7788FF",title_color="#CCFFFF")
z_p_hl=BoxLayout(orientation="horizontal",spacing="1dp")
z_p_vl=BoxLayout(orientation="vertical",spacing="1dp")
z_p_i=TextInput(text="Введите имя заметки",multiline=False,background_color="#CCFFFF",foreground_color="#4455CC")
z_p_vl.add_widget(z_p_i)
z_c_z=Button(text="Создать",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_ch_z_n=Button(text="Переименовать",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_c_p=Button(text="Отмена",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_p_hl.add_widget(z_c_z)
z_p_hl.add_widget(z_c_p)
z_p_vl.add_widget(z_p_hl)
z_p.content=z_p_vl
z_y_d_z=Button(text="Удалить",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_z_hl=BoxLayout(orientation="vertical",spacing="1dp")
z_z_vl=BoxLayout(orientation="horizontal",size_hint=(1,.89),spacing="1dp")
z_z_vl1=BoxLayout(orientation="horizontal",size_hint=(1,.05),spacing="1dp")
z_z_vl2=BoxLayout(orientation="horizontal",size_hint=(1,.05),spacing="1dp")
z_z_vl3=BoxLayout(orientation="horizontal",size_hint=(1,.05),spacing="1dp")
z_z_hl1=BoxLayout(orientation="vertical",size_hint=(.8,1),spacing="1dp")
z_z_hl2=BoxLayout(orientation="vertical",size_hint=(.2,1),spacing="1dp")
z_l=Label(color="#CCFFFF")
z_s_z=Button(text="Сохранить",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_z_vl1.add_widget(z_l)
z_z_vl1.add_widget(z_s_z)
z_z_hl.add_widget(z_z_vl1)
z_z_d=Label(text="дата создания:",size_hint=(1,.03),color="#CCFFFF")
z_z_d_ch=Label(text="дата последнего изменения:",size_hint=(1,.03),color="#CCFFFF")
z_z_hl.add_widget(z_z_d)
z_z_hl.add_widget(z_z_d_ch)

z_z_vl.add_widget(z_z_hl2)
z_i_z=TextInput(multiline=True,size_hint=(1,.9),background_color="#CCFFFF",foreground_color="#4455CC")
z_z_hl1.add_widget(z_i_z)
z_c_n=Button(text="Переименовать",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_h_l=Button(text="Скрыть",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_z_vl2.add_widget(z_c_n)
z_z_vl2.add_widget(z_h_l)
z_z_hl1.add_widget(z_z_vl2)
z_a_pu=Button(text="В задачи",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_a_s=Button(text="В избранное",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_c_f=Button(text="Формат текста",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
z_z_vl3.add_widget(z_a_pu)
z_z_vl3.add_widget(z_a_s)
z_z_vl3.add_widget(z_c_f)
z_z_hl1.add_widget(z_z_vl3)
z_z_vl.add_widget(z_z_hl1)
z_z_hl.add_widget(z_z_vl)
z_vl.add_widget(z_hl1)
z_vl.add_widget(z_hl2)
z_scr.add_widget(z_vl)
sm.add_widget(z_scr)



#Калькулятор
count_scr=Screen(name="count")
sm.add_widget(count_scr)



#Графики
graph_scr=Screen(name="graph")
#graph_scr.b=(.57,.5,.99,.1)
#Window.clearcolor=graph_scr.b
gr_vl=BoxLayout(orientation="horizontal",spacing="4dp")
gr_hl1=BoxLayout(orientation="vertical",size_hint=(.25,1),spacing="1dp")
gr_scr_back=ScrButton(graph_scr,direction="down",text="На главный экран",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF",size_hint=(1,.04))
gr_hl1.add_widget(gr_scr_back)
gr_apr_l=Label(text="Аппроксимации:",size_hint=(1,.03),color="#CCFFFF", opacity = 0)
gr_apr_kx=Button(text="y = kx",size_hint=(1,.05),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF", disabled = True, opacity = 0)
gr_apr_x=Button(text="y = ax + b",size_hint=(1,.05),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF", disabled = True, opacity = 0)
gr_apr_x2=Button(text="y = ax^2 + bx + c",size_hint=(1,.05),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF", disabled = True, opacity = 0)
gr_apr_x3=Button(text="y = ax^3 + bx^2 + cx + d",size_hint=(1,.05),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF", disabled = True, opacity = 0)
gr_apr_x4=Button(text="y = ax^4 + bx^3 + cx^2 + dx + e",size_hint=(1,.05),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF", disabled = True, opacity = 0)
gr_apr_y2=Button(text="x = ay^2 + by + c",size_hint=(1,.05),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF", disabled = True, opacity = 0)
gr_apr_y3=Button(text="x = ay^3 + by^2 + cy + d",size_hint=(1,.05),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF", disabled = True, opacity = 0)
gr_apr_y4=Button(text="x = ay^4 + by^3 + cy^2 + dy + e",size_hint=(1,.05),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF", disabled = True, opacity = 0)
gr_apr_ex=Button(text="y = a*exp(x)",size_hint=(1,.05),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF", disabled = True, opacity = 0)
gr_apr_sup_ex=Button(text="y = exp(a * x + b)",size_hint=(1,.05),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF", disabled = True, opacity = 0)
gr_apr_lnx=Button(text="y = a*ln(x) + b",size_hint=(1,.05),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF", disabled = True, opacity = 0)
gr_apr_sup_lnx=Button(text="y = a*log_b(x) + c",size_hint=(1,.05),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF", disabled = True, opacity = 0)
gr_apr_divx=Button(text="y = 1 / (ax + b)",size_hint=(1,.05),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF", disabled = True, opacity = 0)
gr_hl1.add_widget(gr_apr_l)
gr_hl1.add_widget(gr_apr_kx)
gr_hl1.add_widget(gr_apr_x)
gr_hl1.add_widget(gr_apr_x2)
gr_hl1.add_widget(gr_apr_x3)
gr_hl1.add_widget(gr_apr_x4)
gr_hl1.add_widget(gr_apr_y2)
gr_hl1.add_widget(gr_apr_y3)
gr_hl1.add_widget(gr_apr_y4)
gr_hl1.add_widget(gr_apr_ex)
gr_hl1.add_widget(gr_apr_sup_ex)
gr_hl1.add_widget(gr_apr_lnx)
gr_hl1.add_widget(gr_apr_sup_lnx)
gr_hl1.add_widget(gr_apr_divx)

gr_hl2=BoxLayout(orientation="vertical",spacing="1dp")
gr_l_gr=Button(text="Загрузить файл excel",size_hint=(1,.05),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
gr_hl2.add_widget(gr_l_gr)
gr_a_gr=Button(text="Ввести массивы значений",size_hint=(1,.05),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
gr_hl2.add_widget(gr_a_gr)
gr_img = Image(source = 'snow.jpg',color="#CCFFFF")
gr_hl2.add_widget(gr_img)

gr_vl1=BoxLayout(orientation="horizontal",spacing="4dp")
gr_hl3=BoxLayout(orientation="vertical",size_hint=(.5,1),spacing="1dp")
gr_hl4=BoxLayout(orientation="vertical",size_hint=(.5,1),spacing="1dp")
gr_l_x=Label(text="Введите значения x:",size_hint=(1,.03),color="#CCFFFF")
gr_l_y=Label(text="Введите значения y",size_hint=(1,.03),color="#CCFFFF")
gr_i_x=TextInput(multiline=True,size_hint=(1,.9),background_color="#CCFFFF",foreground_color="#4455CC")
gr_i_y=TextInput(multiline=True,size_hint=(1,.9),background_color="#CCFFFF",foreground_color="#4455CC")
gr_hl3.add_widget(gr_l_x)
gr_hl3.add_widget(gr_i_x)
gr_hl4.add_widget(gr_l_y)
gr_hl4.add_widget(gr_i_y)
gr_vl1.add_widget(gr_hl3)
gr_vl1.add_widget(gr_hl4)
gr_hl=BoxLayout(orientation="vertical",size_hint=(1,1),spacing="1dp")
gr_sh_b=Button(text="Вывести",size_hint=(1,.04),markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
gr_hl.add_widget(gr_vl1)
gr_hl.add_widget(gr_sh_b)

gr_vl.add_widget(gr_hl1)
gr_vl.add_widget(gr_hl2)
graph_scr.add_widget(gr_vl)
sm.add_widget(graph_scr)





f_scr=Screen(name="foto")
sm.add_widget(f_scr)
txt_scr=Screen(name="txt")
sm.add_widget(txt_scr)
tabl_scr=Screen(name="tabl")
sm.add_widget(tabl_scr)
plan_scr=Screen(name="plan")
sm.add_widget(plan_scr)
pre_scr=Screen(name="present")
sm.add_widget(pre_scr)
r_scr=Screen(name="rec")
sm.add_widget(r_scr)
pic_scr=Screen(name="pic")
sm.add_widget(pic_scr)
comic_scr=Screen(name="comic")
sm.add_widget(comic_scr)
a_scr=Screen(name="ani")
sm.add_widget(a_scr)
set_scr=Screen(name="set")
sm.add_widget(set_scr)
b_scr=Screen(name="book")
sm.add_widget(b_scr)
somic_scr=Screen(name="Somic")
sm.add_widget(somic_scr)



#Работа кнопок
class ZB(Button):
    def __init__(self,**kwargs):
        super().__init__(**kwargs)
        self.on_press=lambda:self.pres_zam(self)
    def pres_zam(self,sellf):
        if z_d_z.text=="Отмена":
            app.showPopup_d(sellf)
        elif z_d_z.text=="Удалить заметку":
            app.open_zam(sellf)

class ZtB(Button):
    def __init__(self,**kwargs):
        super().__init__(**kwargs)
        self.on_press=lambda:self.pres_teg(self)
    def pres_teg(self,sellf):
        pass
        #if z_d_z.text=="Отмена":
        #    app.showPopup_d(sellf)
        #elif z_d_z.text=="Удалить заметку":
        #    app.open_zam(sellf)


class SomicApp(App):
    def build(self):
        try:
            with open("somic_zam_list.json","r",encoding="utf-8") as file:
                z_dict_start=json.load(file)
            with open("somic_zam_dict.json","r",encoding="utf-8") as file:
                z_n_btn_dict_start=json.load(file)
            for i in z_n_btn_dict_start:
                app.btn=ZB(text=z_dict_start[i]["Название заметки"],size_hint=(1,None),height="44sp",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
                z_dict[app.btn]=z_dict_start[i]
                z_n_btn_dict.append(app.btn)
                z_sh_btn_dict.append(app.btn)
        except:
            pass
        for i in z_dict:
            d.add_widget(i)
        
        try:
            with open("somic_zam_teg list.json","r",encoding="utf-8") as file:
                z_teg_dict_start=json.load(file)
            with open("somic_zam_teg dict.json","r",encoding="utf-8") as file:
                z_a_teg_dict_start=json.load(file)
            for i in z_a_teg_dict_start:
                app.teg=ZtB(text=z_teg_dict_start[i]["Название тега"],size_hint=(1,None),height="30sp",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
                z_teg_dict[app.teg]=z_teg_dict_start[i]
                z_a_teg_dict.append(app.teg)
                z_sh_teg_dict.append(app.teg)
        except:
            app.teg=ZtB(text="Избранное",size_hint=(1,None),height="30sp",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
            z_teg_dict[self.teg]={"Название тега":"Избранное","Список заметок":[]}
            z_a_teg_dict.append(app.teg)
            z_sh_teg_dict.append(app.teg)
            app.teg=ZtB(text="Задачи",size_hint=(1,None),height="30sp",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
            z_teg_dict[self.teg]={"Название тега":"Задачи","Список заметок":[],"Таймер задачи":[],"Статус задачи":[]}
            z_a_teg_dict.append(app.teg)
            z_sh_teg_dict.append(app.teg)
        for i in z_teg_dict:
            z_d_t.add_widget(i)

        self.icon="snow.jpg"
        self.title="SOMIK"
        Config.window_icon="snow.jpg"        
        return sm
    def showDropdown(self):
        d.open(z_d_b)
        z_d_b.text="Скрыть список заметок"
        z_a_z.disabled=True
        z_d_z.disabled=True
        z_f_i.disabled=True
        z_f_txt_b.disabled=True
        z_d_f_b.disabled=True
        z_f_tg_b.disabled=True
        z_d_t_sh.disabled=True
    def change_z_d_b_txt(self):
        z_d_b.text="Показать список заметок"
        if z_a_z.dis==0:
            z_a_z.disabled=False
        z_d_z.disabled=False
        z_f_i.disabled=False
        z_f_txt_b.disabled=False
        z_d_f_b.disabled=False
        z_f_tg_b.disabled=False
        z_d_t_sh.disabled=False
        if z_d_z.text=="Отмена":
            z_hl2.remove_widget(z_f_tg_b)
            z_hl2.remove_widget(z_vl1)
            z_hl2.remove_widget(z_f_i)
            z_hl2.remove_widget(z_pass)
            z_hl2.remove_widget(z_d_z)
            z_hl2.remove_widget(z_l_ch)
            z_hl2.add_widget(z_d_z)
            z_hl2.add_widget(z_d_b)
            z_hl2.add_widget(z_pass)
            z_hl2.add_widget(z_f_i)
            z_hl2.add_widget(z_vl1)
            z_hl2.add_widget(z_f_tg_b)
            z_d_z.text="Удалить заметку"
    def showPopup_c(self):
        if z_p.title=="Вы точно хотите удалить заметку?":
            z_p_hl.remove_widget(z_y_d_z)
            z_p_hl.remove_widget(z_c_p)
            z_p.title="Создать заметку"
            z_p_hl.add_widget(z_c_z)
            z_p_hl.add_widget(z_c_p)
            z_p.content=z_p_vl
            z_p_vl.add_widget(z_p_hl)
        if z_p.title=="Переименовать заметку":
            z_p_hl.remove_widget(z_ch_z_n)
            z_p_hl.remove_widget(z_c_p) 
            z_p.title="Создать заметку"
            z_p_hl.add_widget(z_c_z)
            z_p_hl.add_widget(z_c_p)   
        z_p.open()
        #z_c_z.on_press=lambda:app.createZam
    def showPopup_ch(self):
        if z_p.title=="Создать заметку":
            z_p_hl.remove_widget(z_c_z)
            z_p_hl.remove_widget(z_c_p)
            z_p.title="Переименовать заметку"
            z_p_hl.add_widget(z_ch_z_n) 
            z_p_hl.add_widget(z_c_p)
        z_p.open()
        #z_ch_z_n.on_press=lambda:app.nameZam
    def ch_d_z(self):
        z_a_z.disabled=True
        z_f_i.disabled=True
        z_f_txt_b.disabled=True
        z_d_f_b.disabled=True
        z_f_tg_b.disabled=True
        z_d_t_sh.disabled=True
        z_hl2.remove_widget(z_f_tg_b)
        z_hl2.remove_widget(z_vl1)
        z_hl2.remove_widget(z_f_i)
        z_hl2.remove_widget(z_pass)
        z_hl2.remove_widget(z_d_b)
        z_hl2.remove_widget(z_d_z)
        z_hl2.add_widget(z_l_ch)
        z_hl2.add_widget(z_d_z)
        z_hl2.add_widget(z_pass)
        z_hl2.add_widget(z_f_i)
        z_hl2.add_widget(z_vl1)
        z_hl2.add_widget(z_f_tg_b)
        z_d_z.text="Отмена"
        d.open(z_d_z)
        #for key in z_dict:
            #key.on_select=app.showPopup_d(key)            
    def showPopup_d(self,de):
        #print(z_dict[d]["Название заметки"])
        d.dismiss()
        if z_p.title!="Вы точно хотите удалить заметку?":
            z_p_vl.remove_widget(z_p_hl)
            if z_p.title=="Создать заметку":
                z_p_hl.remove_widget(z_c_z)
            elif z_p.title=="Переименовать заметку":
                z_p_hl.remove_widget(z_ch_z_n)
            z_p.title="Вы точно хотите удалить заметку?"
            z_p_hl.remove_widget(z_c_p)
            z_p_hl.add_widget(z_y_d_z)
            z_p_hl.add_widget(z_c_p)
            z_p.content=z_p_hl
        z_p.open()
        #z_y_d_z.on_press=app.del_zam(de)
        z_y_d_z.on_press=lambda:app.del_zam(de)
    def closePopup(self):
        z_p.dismiss()
        z_p_i.text="Введите имя заметки"
    def createZam(self):
        t=z_p_i.text
        d_n,m,data,tim,y=ctime(time()).split()
        if d_n=="Mon":
            d_n="Понедельник"
        elif d_n=="Tue":
            d_n="Вторник"
        elif d_n=="Wed":
            d_n="Среда"
        elif d_n=="Thu":
            d_n="Четверг"
        elif d_n=="Fri":
            d_n="Пятница"
        elif d_n=="Sat":
            d_n="Суббота"
        elif d_n=="Sun":
            d_n="Воскресенье"
        if graph_scr=="Jan":
            m="января"
        elif m=="Feb":
            m="февраля"
        if graph_scr=="Mar":
            m="марта"
        elif m=="Apr":
            m="апреля"
        if graph_scr=="May":
            m="мая"
        elif m=="Jun":
            m="июня"
        if graph_scr=="Jul":
            m="июля"
        elif m=="Aug":
            m="августа"
        if graph_scr=="Sep":
            m="сентября"
        elif m=="Oct":
            m="октября"
        if graph_scr=="Nov":
            m="ноября"
        elif m=="Dec":
            m="декабря"
        full_data=d_n+", "+data+" "+m+" "+y+"года "+tim
        z_z_d.text=z_z_d.text+" "+full_data
        app.closePopup()
        if t=="Введите имя заметки" or t=="":
            t="Без названия"
        self.btn=ZB(text=t,size_hint=(1,None),height="44sp",markup=True,background_normal="",background_color="#4455CC",color="#CCFFFF")
        z_scr.b=self.btn
        #self.on_press=app.showPopup_d(self.btn)
        z_dict[self.btn]={"Название заметки":t,"Текст заметки":"","Теги заметки":[],"Дата создания":full_data,"Дата последнего изменения":full_data}
        d.add_widget(self.btn)
        #self.on_release=app.showPopup_d(self.btn)
        z_n_btn_dict.append(self.btn)
        z_sh_btn_dict.append(self.btn)
        #self.btn.on_release=lambda:app.showPopup_d(self.btn)
        z_scr.remove_widget(z_vl)
        z_l.text=t
        z_scr.add_widget(z_z_hl)
        #z_c_n.on_press=lambda:app.showPopup_ch
        #z_ch_z_n.on_press=lambda:app.nameZam
    def nameZam(self):
        t=z_p_i.text
        app.closePopup()
        if t=="Введите имя заметки" or t=="":
            t="Без названия"
        z_dict[z_scr.b]["Название заметки"]=t
        z_scr.b.text=t
        z_l.text=t
    def saveZam(self):
        d_n,m,data,tim,y=ctime(time()).split()
        if d_n=="Mon":
            d_n="Понедельник"
        elif d_n=="Tue":
            d_n="Вторник"
        elif d_n=="Wed":
            d_n="Среда"
        elif d_n=="Thu":
            d_n="Четверг"
        elif d_n=="Fri":
            d_n="Пятница"
        elif d_n=="Sat":
            d_n="Суббота"
        elif d_n=="Sun":
            d_n="Воскресенье"
        if graph_scr=="Jan":
            m="января"
        elif m=="Feb":
            m="февраля"
        if graph_scr=="Mar":
            m="марта"
        elif m=="Apr":
            m="апреля"
        if graph_scr=="May":
            m="мая"
        elif m=="Jun":
            m="июня"
        if graph_scr=="Jul":
            m="июля"
        elif m=="Aug":
            m="августа"
        if graph_scr=="Sep":
            m="сентября"
        elif m=="Oct":
            m="октября"
        if graph_scr=="Nov":
            m="ноября"
        elif m=="Dec":
            m="декабря"
        full_v_data=d_n+", "+data+" "+m+" "+y+"года "+tim
        if z_dict[z_scr.b]["Текст заметки"]!=z_i_z.text:
            z_dict[z_scr.b]["Дата последнего изменения"]=full_v_data
        z_dict[z_scr.b]["Дата последнего посещения"]=full_v_data
        z_dict[z_scr.b]["Текст заметки"]=z_i_z.text
        z_i_z.text=""
        z_z_d.text="дата создания:"
        z_z_d_ch.text="дата последнего изменения:"
        z_scr.remove_widget(z_z_hl)
        z_scr.add_widget(z_vl)
    def del_zam(self,dele):
        app.closePopup()
        d.remove_widget(dele)
        del z_dict[dele]
        z_n_btn_dict.remove(dele)
        z_sh_btn_dict.remove(dele)
    def hi(self):
        if z_h_l.text=="Скрыть":
            z_z_vl2.remove_widget(z_h_l)
            z_z_hl1.remove_widget(z_z_vl2)
            z_z_hl1.remove_widget(z_z_vl3)
            z_z_hl1.add_widget(z_h_l)
            z_h_l.text="Показать"
            z_h_l.size_hint=(1, .03)
        elif z_h_l.text=="Показать":
            z_z_hl1.remove_widget(z_h_l)
            z_h_l.text="Скрыть"
            z_h_l.size_hint=(1, 1)
            z_z_vl2.add_widget(z_h_l)
            z_z_hl1.add_widget(z_z_vl2)
            z_z_hl1.add_widget(z_z_vl3)
    def open_zam(self,za):
        d.dismiss()
        z_scr.b=za
        #z_dict[self.btn]={"Название заметки":t,"Текст заметки":"","Теги заметки":[],"Дата создания":full_data,"Дата последнего изменения":full_data}
        z_scr.remove_widget(z_vl)
        z_l.text=z_dict[za]["Название заметки"]
        z_i_z.text=z_dict[za]["Текст заметки"]
        z_z_d.text="дата создания: "+z_dict[za]["Дата создания"]
        z_z_d_ch.text="дата последнего изменения: "+z_dict[za]["Дата последнего изменения"]
        z_scr.add_widget(z_z_hl)
    def find_zam(self):
        if z_f_i.text=="" or z_f_i.text=="Введите текст/тег" or z_f_i.text=="Вы забыли ввести текст/тег":
            z_f_i.text="Вы забыли ввести текст/тег"
        else:
            z_a_z.disabled=True
            z_a_z.dis=1
            for i in z_sh_btn_dict:
                if z_f_i.text.lower() in i.text.lower() or z_f_i.text.lower() in z_dict[i]["Текст заметки"].lower():
                    pass
                else:
                    z_sh_btn_dict.remove(i)
            for i in z_dict:
                if z_f_i.text.lower() in z_dict[i]["Название заметки"].lower() or z_f_i.text.lower() in z_dict[i]["Текст заметки"].lower():
                    pass
                else:
                    d.remove_widget(i)
            z_f_i.text="Введите текст/тег"
    def sh_all_zam(self):
        z_a_z.disabled=False
        z_a_z.dis=0
        for i in z_sh_btn_dict:
            d.remove_widget(i)
        for i in z_sh_btn_dict:
            z_sh_btn_dict.remove(i)
        for i in z_n_btn_dict:
            d.add_widget(i)
            z_sh_btn_dict.append(i)
        z_f_i.text="Введите текст/тег"
    def show_teg_d(self):
        z_d_t.open(z_d_t_sh)
        z_d_t_sh.text="Скрыть список тегов"
        z_a_z.disabled=True
        z_d_z.disabled=True
        z_f_i.disabled=True
        z_f_txt_b.disabled=True
        z_d_f_b.disabled=True
        z_f_tg_b.disabled=True
        z_d_b.disabled=True
    def change_z_d_t_sh_txt(self):
        z_d_t_sh.text="Показать список тегов"
        z_a_z.disabled=False
        z_d_z.disabled=False
        z_f_i.disabled=False
        z_f_txt_b.disabled=False
        z_d_f_b.disabled=False
        z_f_tg_b.disabled=False
        z_d_b.disabled=False
    def write_xy(self):
        graph_scr.remove_widget(gr_vl)
        gr_apr_kx.disabled=False
        gr_apr_x.disabled=False
        gr_apr_x2.disabled=False
        gr_apr_x3.disabled=False
        gr_apr_x4.disabled=False
        gr_apr_y2.disabled=False
        gr_apr_y3.disabled=False
        gr_apr_y4.disabled=False
        gr_apr_ex.disabled=False
        gr_apr_sup_ex.disabled=False
        gr_apr_lnx.disabled=False
        gr_apr_sup_lnx.disabled=False
        gr_apr_divx.disabled=False
        gr_apr_l.opacity = 1
        gr_apr_kx.opacity = 1
        gr_apr_x.opacity = 1
        gr_apr_x2.opacity = 1
        gr_apr_x3.opacity = 1
        gr_apr_x4.opacity = 1
        gr_apr_y2.opacity = 1
        gr_apr_y3.opacity = 1
        gr_apr_y4.opacity = 1
        gr_apr_ex.opacity = 1
        gr_apr_sup_ex.opacity = 1
        gr_apr_lnx.opacity = 1
        gr_apr_sup_lnx.opacity = 1
        gr_apr_divx.opacity = 1
        graph_scr.add_widget(gr_hl)
    def show_xy(self):
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'snow.jpg'
        txt_x = gr_i_x.text.split('\n')
        txt_y = gr_i_y.text.split('\n')
        t = True
        if len(txt_x) == len(txt_y):
            for i in range(len(txt_x)):
                try:
                    txt_x[i] = float(txt_x[i])
                    txt_y[i] = float(txt_y[i])
                except:
                    t = False
        else:
            t = False
        if t:
            x = np.array(txt_x)
            y = np.array(txt_y)
            plt.close()
            plt.plot(x, y, marker = 'o', markersize = 2, linewidth = 0.5, linestyle='dashed', color = 'blue')
            plt.savefig('graphic.png')
            Cache.remove('kv.image')
            Cache.remove('kv.texture')
            gr_img.source = 'graphic.png'
            graph_scr.remove_widget(gr_hl)
            graph_scr.add_widget(gr_vl)
            os.remove('graphic.png')
        else:
            gr_i_x.text = "Данные введены некорректно"
            gr_i_y.text = ""
    def approx_kx(self):
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'snow.jpg'
        txt_x = gr_i_x.text.split('\n')
        txt_y = gr_i_y.text.split('\n')
        for i in range(len(txt_x)):
            txt_x[i] = float(txt_x[i])
            txt_y[i] = float(txt_y[i])
        x = np.array(txt_x)
        y = np.array(txt_y)
        plt.close()
        ans, pcov = curve_fit(kx, x, y)
        plt.plot(x, y, marker = 'o', markersize = 2, linewidth = 0.5, linestyle='dashed', color = 'blue')
        x1 = np.arange(min(x), max(x), (max(x) - min(x)) / 1000)
        y1 = np.array([kx(i, ans[0]) for i in x1])
        plt.plot(x1, y1, marker = 'o', markersize = 0.5, linewidth = 0.5, color = 'purple', label = f'k = {ans[0]}')
        plt.legend(fontsize = 7)
        plt.savefig('graphic.png')
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'graphic.png'
        os.remove('graphic.png')
    def approx_x(self):
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'snow.jpg'
        txt_x = gr_i_x.text.split('\n')
        txt_y = gr_i_y.text.split('\n')
        for i in range(len(txt_x)):
            txt_x[i] = float(txt_x[i])
            txt_y[i] = float(txt_y[i])
        x = np.array(txt_x)
        y = np.array(txt_y)
        plt.close()
        ans, pcov = curve_fit(x_, x, y)
        plt.plot(x, y, marker = 'o', markersize = 2, linewidth = 0.5, linestyle='dashed', color = 'blue')
        x1 = np.arange(min(x), max(x), (max(x) - min(x)) / 1000)
        y1 = np.array([x_(i, ans[0], ans[1]) for i in x1])
        plt.plot(x1, y1, marker = 'o', markersize = 0.5, linewidth = 0.5, color = 'purple', label = f'a = {ans[0]}\nb = {ans[1]}')
        plt.legend(fontsize = 7)
        plt.savefig('graphic.png')
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'graphic.png'
        os.remove('graphic.png')
    def approx_x2(self):
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'snow.jpg'
        txt_x = gr_i_x.text.split('\n')
        txt_y = gr_i_y.text.split('\n')
        for i in range(len(txt_x)):
            txt_x[i] = float(txt_x[i])
            txt_y[i] = float(txt_y[i])
        x = np.array(txt_x)
        y = np.array(txt_y)
        plt.close()
        ans, pcov = curve_fit(x2, x, y)
        plt.plot(x, y, marker = 'o', markersize = 2, linewidth = 0.5, linestyle='dashed', color = 'blue')
        x1 = np.arange(min(x), max(x), (max(x) - min(x)) / 1000)
        y1 = np.array([x2(i, ans[0], ans[1], ans[2]) for i in x1])
        plt.plot(x1, y1, marker = 'o', markersize = 0.5, linewidth = 0.5, color = 'purple', label = f'a = {ans[0]}\nb = {ans[1]}\nc = {ans[2]}')
        plt.legend(fontsize = 7)
        plt.savefig('graphic.png')
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'graphic.png'
        os.remove('graphic.png')
    def approx_x3(self):
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'snow.jpg'
        txt_x = gr_i_x.text.split('\n')
        txt_y = gr_i_y.text.split('\n')
        for i in range(len(txt_x)):
            txt_x[i] = float(txt_x[i])
            txt_y[i] = float(txt_y[i])
        x = np.array(txt_x)
        y = np.array(txt_y)
        plt.close()
        ans, pcov = curve_fit(x3, x, y)
        plt.plot(x, y, marker = 'o', markersize = 2, linewidth = 0.5, linestyle='dashed', color = 'blue')
        x1 = np.arange(min(x), max(x), (max(x) - min(x)) / 1000)
        y1 = np.array([x3(i, ans[0], ans[1], ans[2], ans[3]) for i in x1])
        plt.plot(x1, y1, marker = 'o', markersize = 0.5, linewidth = 0.5, color = 'purple', label = f'a = {ans[0]}\nb = {ans[1]}\nc = {ans[2]}\nd = {ans[3]}')
        plt.legend(fontsize = 7)
        plt.savefig('graphic.png')
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'graphic.png'
        os.remove('graphic.png')
    def approx_x4(self):
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'snow.jpg'
        txt_x = gr_i_x.text.split('\n')
        txt_y = gr_i_y.text.split('\n')
        for i in range(len(txt_x)):
            txt_x[i] = float(txt_x[i])
            txt_y[i] = float(txt_y[i])
        x = np.array(txt_x)
        y = np.array(txt_y)
        plt.close()
        ans, pcov = curve_fit(x4, x, y)
        plt.plot(x, y, marker = 'o', markersize = 2, linewidth = 0.5, linestyle='dashed', color = 'blue')
        x1 = np.arange(min(x), max(x), (max(x) - min(x)) / 1000)
        y1 = np.array([x4(i, ans[0], ans[1], ans[2], ans[3], ans[4]) for i in x1])
        plt.plot(x1, y1, marker = 'o', markersize = 0.5, linewidth = 0.5, color = 'purple', label = f'a = {ans[0]}\nb = {ans[1]}\nc = {ans[2]}\nd = {ans[3]}\ne = {ans[4]}')
        plt.legend(fontsize = 7)
        plt.savefig('graphic.png')
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'graphic.png'
        os.remove('graphic.png')
    def approx_y2(self):
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'snow.jpg'
        txt_x = gr_i_x.text.split('\n')
        txt_y = gr_i_y.text.split('\n')
        for i in range(len(txt_x)):
            txt_x[i] = float(txt_x[i])
            txt_y[i] = float(txt_y[i])
        x = np.array(txt_x)
        y = np.array(txt_y)
        plt.close()
        ans, pcov = curve_fit(x2, y, x)
        plt.plot(x, y, marker = 'o', markersize = 2, linewidth = 0.5, linestyle='dashed', color = 'blue')
        y1 = np.arange(min(y), max(y), (max(y) - min(y)) / 1000)
        x1 = np.array([x2(i, ans[0], ans[1], ans[2]) for i in y1])
        plt.plot(x1, y1, marker = 'o', markersize = 0.5, linewidth = 0.5, color = 'purple', label = f'a = {ans[0]}\nb = {ans[1]}\nc = {ans[2]}')
        plt.legend(fontsize = 7)
        plt.savefig('graphic.png')
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'graphic.png'
        os.remove('graphic.png')
    def approx_y3(self):
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'snow.jpg'
        txt_x = gr_i_x.text.split('\n')
        txt_y = gr_i_y.text.split('\n')
        for i in range(len(txt_x)):
            txt_x[i] = float(txt_x[i])
            txt_y[i] = float(txt_y[i])
        x = np.array(txt_x)
        y = np.array(txt_y)
        plt.close()
        ans, pcov = curve_fit(x3, y, x)
        plt.plot(x, y, marker = 'o', markersize = 2, linewidth = 0.5, linestyle='dashed', color = 'blue')
        y1 = np.arange(min(y), max(y), (max(y) - min(y)) / 1000)
        x1 = np.array([x3(i, ans[0], ans[1], ans[2], ans[3]) for i in y1])
        plt.plot(x1, y1, marker = 'o', markersize = 0.5, linewidth = 0.5, color = 'purple', label = f'a = {ans[0]}\nb = {ans[1]}\nc = {ans[2]}\nd = {ans[3]}')
        plt.legend(fontsize = 7)
        plt.savefig('graphic.png')
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'graphic.png'
        os.remove('graphic.png')
    def approx_y4(self):
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'snow.jpg'
        txt_x = gr_i_x.text.split('\n')
        txt_y = gr_i_y.text.split('\n')
        for i in range(len(txt_x)):
            txt_x[i] = float(txt_x[i])
            txt_y[i] = float(txt_y[i])
        x = np.array(txt_x)
        y = np.array(txt_y)
        plt.close()
        ans, pcov = curve_fit(x4, y, x)
        plt.plot(x, y, marker = 'o', markersize = 2, linewidth = 0.5, linestyle='dashed', color = 'blue')
        y1 = np.arange(min(y), max(y), (max(y) - min(y)) / 1000)
        x1 = np.array([x4(i, ans[0], ans[1], ans[2], ans[3], ans[4]) for i in y1])
        plt.plot(x1, y1, marker = 'o', markersize = 0.5, linewidth = 0.5, color = 'purple', label = f'a = {ans[0]}\nb = {ans[1]}\nc = {ans[2]}\nd = {ans[3]}\ne = {ans[4]}')
        plt.legend(fontsize = 7)
        plt.savefig('graphic.png')
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'graphic.png'
        os.remove('graphic.png')
    def approx_ex(self):
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'snow.jpg'
        txt_x = gr_i_x.text.split('\n')
        txt_y = gr_i_y.text.split('\n')
        for i in range(len(txt_x)):
            txt_x[i] = float(txt_x[i])
            txt_y[i] = float(txt_y[i])
        x = np.array(txt_x)
        y = np.array(txt_y)
        plt.close()
        ans, pcov = curve_fit(ex, x, y)
        plt.plot(x, y, marker = 'o', markersize = 2, linewidth = 0.5, linestyle='dashed', color = 'blue')
        x1 = np.arange(min(x), max(x), (max(x) - min(x)) / 1000)
        y1 = np.array([ex(i, ans[0]) for i in x1])
        plt.plot(x1, y1, marker = 'o', markersize = 0.5, linewidth = 0.5, color = 'purple', label = f'a = {ans[0]}')
        plt.legend(fontsize = 7)
        plt.savefig('graphic.png')
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'graphic.png'
        os.remove('graphic.png')
    def approx_sup_ex(self):
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'snow.jpg'
        txt_x = gr_i_x.text.split('\n')
        txt_y = gr_i_y.text.split('\n')
        for i in range(len(txt_x)):
            txt_x[i] = float(txt_x[i])
            txt_y[i] = float(txt_y[i])
        x = np.array(txt_x)
        y = np.array(txt_y)
        plt.close()
        ans, pcov = curve_fit(sup_ex, x, y)
        plt.plot(x, y, marker = 'o', markersize = 2, linewidth = 0.5, linestyle='dashed', color = 'blue')
        x1 = np.arange(min(x), max(x), (max(x) - min(x)) / 1000)
        y1 = np.array([sup_ex(i, ans[0], ans[1]) for i in x1])
        plt.plot(x1, y1, marker = 'o', markersize = 0.5, linewidth = 0.5, color = 'purple', label = f'a = {ans[0]}\nb = {ans[1]}')
        plt.legend(fontsize = 7)
        plt.savefig('graphic.png')
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'graphic.png'
        os.remove('graphic.png')
    def approx_lnx(self):
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'snow.jpg'
        txt_x = gr_i_x.text.split('\n')
        txt_y = gr_i_y.text.split('\n')
        for i in range(len(txt_x)):
            txt_x[i] = float(txt_x[i])
            txt_y[i] = float(txt_y[i])
        x = np.array(txt_x)
        y = np.array(txt_y)
        plt.close()
        ans, pcov = curve_fit(lnx, x, y)
        plt.plot(x, y, marker = 'o', markersize = 2, linewidth = 0.5, linestyle='dashed', color = 'blue')
        x1 = np.arange(min(x), max(x), (max(x) - min(x)) / 1000)
        y1 = np.array([lnx(i, ans[0], ans[1]) for i in x1])
        plt.plot(x1, y1, marker = 'o', markersize = 0.5, linewidth = 0.5, color = 'purple', label = f'a = {ans[0]}\nb = {ans[1]}')
        plt.legend(fontsize = 7)
        plt.savefig('graphic.png')
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'graphic.png'
        os.remove('graphic.png')
    def approx_sup_lnx(self):
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'snow.jpg'
        txt_x = gr_i_x.text.split('\n')
        txt_y = gr_i_y.text.split('\n')
        for i in range(len(txt_x)):
            txt_x[i] = float(txt_x[i])
            txt_y[i] = float(txt_y[i])
        x = np.array(txt_x)
        y = np.array(txt_y)
        plt.close()
        ans, pcov = curve_fit(sup_lnx, x, y)
        plt.plot(x, y, marker = 'o', markersize = 2, linewidth = 0.5, linestyle='dashed', color = 'blue')
        x1 = np.arange(min(x), max(x), (max(x) - min(x)) / 1000)
        y1 = np.array([sup_lnx(i, ans[0], ans[1], ans[2]) for i in x1])
        plt.plot(x1, y1, marker = 'o', markersize = 0.5, linewidth = 0.5, color = 'purple', label = f'a = {ans[0]}\nb = {ans[1]}\nc = {ans[2]}')
        plt.legend(fontsize = 7)
        plt.savefig('graphic.png')
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'graphic.png'
        os.remove('graphic.png')
    def approx_divx(self):
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'snow.jpg'
        txt_x = gr_i_x.text.split('\n')
        txt_y = gr_i_y.text.split('\n')
        for i in range(len(txt_x)):
            txt_x[i] = float(txt_x[i])
            txt_y[i] = float(txt_y[i])
        x = np.array(txt_x)
        y = np.array(txt_y)
        plt.close()
        ans, pcov = curve_fit(divx, x, y)
        plt.plot(x, y, marker = 'o', markersize = 2, linewidth = 0.5, linestyle='dashed', color = 'blue')
        x1 = np.arange(min(x), max(x), (max(x) - min(x)) / 1000)
        y1 = np.array([divx(i, ans[0], ans[1]) for i in x1])
        plt.plot(x1, y1, marker = 'o', markersize = 0.5, linewidth = 0.5, color = 'purple', label = f'a = {ans[0]}\nb = {ans[1]}')
        plt.legend(fontsize = 7)
        plt.savefig('graphic.png')
        Cache.remove('kv.image')
        Cache.remove('kv.texture')
        gr_img.source = 'graphic.png'
        os.remove('graphic.png')


        

app=SomicApp()

#z_scr_back.on_press=app.ch_scr

z_d_b.on_release=app.showDropdown
d.on_dismiss=app.change_z_d_b_txt
z_a_z.on_press=app.showPopup_c
z_c_n.on_press=app.showPopup_ch
z_c_z.on_press=app.createZam
z_ch_z_n.on_press=app.nameZam
z_d_z.on_release=app.ch_d_z
z_c_p.on_press=app.closePopup
z_s_z.on_press=app.saveZam
z_h_l.on_press=app.hi
z_f_txt_b.on_press=app.find_zam
z_d_f_b.on_press=app.sh_all_zam
z_d_t_sh.on_release=app.show_teg_d
z_d_t.on_dismiss=app.change_z_d_t_sh_txt

gr_a_gr.on_press=app.write_xy
gr_sh_b.on_press=app.show_xy
gr_apr_kx.on_press=app.approx_kx
gr_apr_x.on_press=app.approx_x
gr_apr_x2.on_press=app.approx_x2
gr_apr_x3.on_press=app.approx_x3
gr_apr_x4.on_press=app.approx_x4
gr_apr_y2.on_press=app.approx_y2
gr_apr_y3.on_press=app.approx_y3
gr_apr_y4.on_press=app.approx_y4
gr_apr_ex.on_press=app.approx_ex
gr_apr_sup_ex.on_press=app.approx_sup_ex
gr_apr_lnx.on_press=app.approx_lnx
gr_apr_sup_lnx.on_press=app.approx_sup_lnx
gr_apr_divx.on_press=app.approx_divx

app.run()

js_zam_dict=[]
js_zam_list={}
app.js=1
for i in z_n_btn_dict:
    if z_dict[i]["Название заметки"] in js_zam_dict:
        js_zam_dict.append(z_dict[i]["Название заметки"]+" ~"+str(app.js))
        js_zam_list[z_dict[i]["Название заметки"]+" ~"+str(app.js)]=z_dict[i]
        app.js+=1
    else:
        js_zam_dict.append(z_dict[i]["Название заметки"])
        js_zam_list[z_dict[i]["Название заметки"]]=z_dict[i]
with open("somic_zam_list.json","w",encoding="utf-8") as file:
    json.dump(js_zam_list, file)
with open("somic_zam_dict.json","w",encoding="utf-8") as file:
    json.dump(js_zam_dict, file)

js_teg_dict=[]
js_teg_list={}
app.js=1
for i in z_a_teg_dict:
    if z_teg_dict[i]["Название тега"] in js_teg_dict:
        js_teg_dict.append(z_teg_dict[i]["Название тега"]+" ~"+str(app.js))
        js_teg_list[z_teg_dict[i]["Название тега"]+" ~"+str(app.js)]=z_teg_dict[i]
        app.js+=1
    else:
        js_teg_dict.append(z_teg_dict[i]["Название тега"])
        js_teg_list[z_teg_dict[i]["Название тега"]]=z_teg_dict[i]
with open("somic_zam_teg list.json","w",encoding="utf-8") as file:
    json.dump(js_teg_list, file)
with open("somic_zam_teg dict.json","w",encoding="utf-8") as file:
    json.dump(js_teg_dict, file)