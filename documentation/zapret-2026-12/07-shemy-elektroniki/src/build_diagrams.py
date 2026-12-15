#!/usr/bin/env python3
"""Generate the vector PDF and page PNGs. Requires reportlab and pymupdf."""
from pathlib import Path
import math
import pymupdf
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

OUT=Path(__file__).resolve().parents[1]
FONT='/usr/share/fonts/truetype/dejavu/'
pdfmetrics.registerFont(TTFont('D',FONT+'DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DB',FONT+'DejaVuSans-Bold.ttf'))
W,H=1600,1100
C={'bg':'#071520','panel':'#102733','panel2':'#183441','stroke':'#38525a','white':'#e9f5f3','sub':'#acbfc5','cyan':'#62d8d0','gold':'#edbf65','red':'#f67d72','green':'#57c695','blue':'#83bdfa','wire':'#85b6b3','pcb':'#0e524b','chip':'#121c20'}
def fill(k): c.setFillColor(HexColor(C.get(k,k)))
def stroke(k): c.setStrokeColor(HexColor(C.get(k,k)))
def box(x,y,w,h,color='panel',edge=None,r=10,lw=1):
 fill(color); stroke(edge or color); c.setLineWidth(lw); c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=1)
def line(x1,y1,x2,y2,k='wire',width=2,dash=None):
 stroke(k);c.setLineWidth(width);c.setDash(dash or []);c.line(x1,H-y1,x2,H-y2);c.setDash([])
def txt(x,y,t,size=17,k='white',bold=False):
 fill(k);c.setFont('DB' if bold else 'D',size);c.drawString(x,H-y-size,t)
def rt(x,y,t,size=17,k='white',bold=False):
 fill(k);c.setFont('DB' if bold else 'D',size);c.drawRightString(x,H-y-size,t)
def dot(x,y,k='cyan',r=4):
 fill(k);c.circle(x,H-y,r,stroke=0,fill=1)
def header(n,title,sub):
 fill('bg');c.rect(0,0,W,H,fill=1,stroke=0)
 box(55,43,7,28,'cyan',r=2);txt(77,39,'BULKA_v1   /   ИНЖЕНЕРНЫЙ ОБЗОР',15,'cyan',True)
 rt(1540,41,'ZAPRET fb912e8   •   13.12.2026',14,'sub')
 txt(55,86,title,36,'white',True);txt(57,145,sub,17,'sub')
 line(55,183,1545,183,'stroke')
 box(55,1010,1490,47,'panel2',r=6)
 txt(75,1023,'СПРАВОЧНАЯ СХЕМА • ПРОВЕРИТЬ ФАКТИЧЕСКУЮ ПРОВОДКУ • НЕ ЯВЛЯЕТСЯ ДОПУСКОМ К ВКЛЮЧЕНИЮ',14,'gold',True)
 rt(1538,1070,f'{n:02d} / 04',12,'sub')
def labelbox(x,y,w,h,title,sub='',color='panel2',tag=None):
 box(x,y,w,h,color,'stroke',12);box(x+13,y+13,7,h-26,'cyan',r=3)
 txt(x+31,y+19,title,19,'white',True)
 if sub: txt(x+31,y+51,sub,14,'sub')
 if tag:rt(x+w-15,y+17,tag,12,'cyan',True)
def pcb(x,y,w,h,title,sub):
 box(x+5,y+8,w,h,'#030d12',r=15);box(x,y,w,h,'pcb','#4e8f81',15)
 for dx in (17,w-17):
  for dy in (17,h-17):
   fill('#c8b784');c.circle(x+dx,H-(y+dy),6,stroke=0,fill=1);fill('#24343a');c.circle(x+dx,H-(y+dy),3,stroke=0,fill=1)
 txt(x+30,y+23,title,21,'white',True);txt(x+30,y+55,sub,13,'#b4e1d3')
 # visual indication only: not actual form factor
 box(x+w-91,y+24,57,43,'#a6b1b2','#d2d7d2',3)
 box(x+w*.32,y+h*.41,w*.36,h*.20,'chip','#68777a',4)
 txt(x+w*.35,y+h*.44,'ATmega',16,'sub',True)
 for i in range(8):
  line(x+w*.32-11,y+h*.42+i*8,x+w*.32,y+h*.42+i*8,'#839795',2)
  line(x+w*.68,y+h*.42+i*8,x+w*.68+11,y+h*.42+i*8,'#839795',2)
def note(x,y,w,h,title,rows):
 box(x,y,w,h,'panel2','stroke',9);txt(x+17,y+14,title,16,'gold',True)
 for i,t in enumerate(rows):txt(x+17,y+44+i*25,t,14,'sub')

def page1():
 header(1,'01  /  Вся электроника: состав и связи','Логическая топология проекта • линии показывают функции, а не утверждённую разводку')
 labelbox(635,230,330,90,'БОРТОВОЙ ПК','Ubuntu · сервер Zapret',tag='USB / СЕТЬ')
 labelbox(90,390,285,92,'МОТОРНЫЙ FRONT','Mega fw30 · FL + FR')
 labelbox(90,570,285,92,'МОТОРНЫЙ REAR','Mega fw30 · RL + RR')
 labelbox(90,750,285,92,'МОДУЛЬ ДАТЧИКОВ','Mega fw5 · отдельная плата')
 labelbox(520,408,320,75,'FL + FR','Руль / тяга / обратная связь')
 labelbox(520,585,320,75,'RL + RR','Руль / тяга / обратная связь')
 labelbox(520,765,320,75,'СВЕТ · ОТСЕК','Дверь / RFID / лента / IMU')
 labelbox(1080,370,415,78,'ЛИДАР','Источник сканов: USB или ROS 2')
 labelbox(1080,486,415,78,'KINECT 360','Глубина · отдельное питание уточнить')
 labelbox(1080,602,415,78,'КАМЕРЫ ×4','USB · назначение проверить физически')
 labelbox(1080,718,415,78,'BMS / JBD','UART через адаптер · уровни проверить')
 # data buses
 line(800,320,800,351,'blue',4);line(60,351,1030,351,'blue',4)
 line(60,351,60,796,'blue',3)
 for yy in (436,616,796):line(60,yy,90,yy,'blue',3);dot(60,yy,'blue')
 for yy in (370,486,602,718):
  line(1030,351,1030,yy+39,'blue',3);line(1030,yy+39,1080,yy+39,'blue',3);dot(1030,yy+39,'blue')
 for yy in (436,616,796):line(375,yy,520,yy,'cyan',3);dot(375,yy);dot(520,yy)
 txt(385,400,'сигналы',13,'cyan');txt(385,580,'сигналы',13,'cyan');txt(385,760,'сигналы',13,'cyan')
 txt(540,324,'ДАННЫЕ И УПРАВЛЕНИЕ',12,'blue',True)
 note(90,887,1405,90,'ПИТАНИЕ И АВАРИЙНЫЙ ОСТАНОВ — СМ. ЛИСТ 04',[
  'Топология условная. Физические порты, модель и источники питания каждого устройства необходимо подтвердить.',
  'Схемы 02–03: назначения выводов из исходников; расположение компонентов нарисовано условно.'])
 c.showPage()

def chart_side(x,y,title,role,rows):
 box(x,y,710,665,'panel','stroke',12);txt(x+20,y+15,title,20,'white',True);rt(x+690,y+19,role,14,'cyan',True)
 txt(x+22,y+58,'ARDUINO',13,'sub',True);txt(x+214,y+58,'СИГНАЛЬНАЯ ЛИНИЯ',13,'sub',True);txt(x+508,y+58,'УСТРОЙСТВО / КОНТАКТ',13,'sub',True)
 for i,(pin,dest,kind) in enumerate(rows):
  yy=y+94+i*53
  box(x+20,yy,135,36,'#244244','stroke',5);txt(x+35,yy+7,pin,16,'white',True)
  line(x+155,yy+18,x+485,yy+18,kind,3);dot(x+155,yy+18,kind,3);dot(x+485,yy+18,kind,3)
  box(x+485,yy,203,36,'#1c3d41','stroke',5);txt(x+495,yy+7,dest,14,'white',True)

def page2():
 header(2,'02  /  Двухканальный моторный модуль fw30','Одинаковая распиновка на FRONT и REAR • FRONT = FL + FR   /   REAR = RL + RR')
 left=[('D6','TB6600 · PUL+','cyan'),('D7','TB6600 · DIR+','cyan'),('D8','TB6600 · ENA+','cyan'),('D3','BLDC · P / PWM','gold'),('D4','BLDC · DIR','gold'),('D5','BLDC · BRAKE','gold'),('D19','BLDC · SC','gold'),('D18','ОПТО · OUT','green'),('D2','KY-040 · CLK','blue'),('D22','KY-040 · DT','blue')]
 right=[('D9','TB6600 · PUL+','cyan'),('D10','TB6600 · DIR+','cyan'),('D11','TB6600 · ENA+','cyan'),('D12','BLDC · P / PWM','gold'),('D23','BLDC · DIR','gold'),('D24','BLDC · BRAKE','gold'),('D21','BLDC · SC','gold'),('D25','ОПТО · OUT','green'),('D20','KY-040 · CLK','blue'),('D26','KY-040 · DT','blue')]
 chart_side(70,215,'КАНАЛ 1  /  ЛЕВЫЙ','FL или RL',left);chart_side(820,215,'КАНАЛ 2  /  ПРАВЫЙ','FR или RR',right)
 note(70,898,1460,99,'ПРЕДЕЛЫ СХЕМЫ',[
  'TB6600 PUL− / DIR− / ENA−: GND по даташиту Zapret; входы ZS-Z11H STOP в нём указаны как неподключаемые.',
  'Точные силовые выводы, подтяжки, питание, интерфейс и пригодность компонентов проверять по устройствам и источнику.'])
 c.showPage()

def page3():
 header(3,'03  /  Модуль датчиков Mega · fw5','Логические сигналы по firmware/sensor_module на fb912e8; устройства и колодки изображены условно')
 rows=[('D20 / SDA','GY-87 · SDA','cyan'),('D21 / SCL','GY-87 · SCL','cyan'),('D9','RC522 · RST *','blue'),('D50','RC522 · MISO *','blue'),('D51','RC522 · MOSI *','blue'),('D52','RC522 · SCK *','blue'),('D53','RC522 · SS / SDA *','blue'),('D6','ЛЕНТА · DIN','green'),('D7','СЕРВО · SIGNAL','green'),('D42','ДВЕРЬ · КОНЦЕВИК','gold'),('D44','ЗУММЕР · SIGNAL','gold')]
 chart_side(60,210,'ШИНЫ И ПЕРИФЕРИЯ','MEGA',rows[:10])
 # right panel custom
 box(810,210,730,665,'panel','stroke',12);txt(830,225,'СВЕТ И ДОПОЛНИТЕЛЬНЫЕ СИГНАЛЫ',20,'white',True)
 rows2=[('D2','РЕЛЕ IN1 · ФАРЫ','gold'),('D3','РЕЛЕ IN2 · ПРАВЫЙ','gold'),('D4','РЕЛЕ IN3 · ЛЕВЫЙ','gold'),('D5','РЕЛЕ IN4 · СТОП','gold'),('D44','АКТ. ЗУММЕР · IN','green')]
 for i,(pin,dest,k) in enumerate(rows2):
  yy=282+i*53;box(832,yy,132,36,'#244244','stroke',5);txt(846,yy+7,pin,16,'white',True);line(964,yy+18,1170,yy+18,k,3);dot(964,yy+18,k,3);dot(1170,yy+18,k,3);box(1170,yy,346,36,'#1c3d41','stroke',5);txt(1181,yy+7,dest,14,'white',True)
 note(832,575,683,259,'ПИТАНИЕ И УРОВНИ',[
  '* RC522: питание 3,3 В. Уровни сигналов',
  '  Mega 5 В → RC522 согласовать по модулям.',
  'GY-87: SDA/SCL, питание по спецификации платы.',
  'Лента и серво: отдельное 5 В питание; GND общий.',
  'Реле активны LOW; драйвер зуммера по его току.',
  'D42: HIGH = закрыто. В коде движение не блокируется.',
  'Полярность и контакты концевика проверить отдельно.'])
 note(60,898,1480,99,'ВАЖНО',[
  'D42: схема исходного проекта описывает контакт к +5 В и подтяжку 10 кОм к GND; проверить конкретный концевик.',
  'Комментарий в начале скетча о реле 2/4 устарел: фактическая функция applyRelays задаёт D3 = правый, D5 = стоп.'])
 c.showPage()

def page4():
 header(4,'04  /  Питание и безопасность: функциональный обзор','Это карта проверки, а не утверждённая силовая схема и не руководство по монтажу')
 labelbox(75,252,315,95,'АКБ + BMS','12S LiFePO4 — старая спецификация',tag='ПРОВЕРИТЬ')
 labelbox(472,252,337,95,'ЗАЩИТА И E-STOP','Исполнение и цепи проверить')
 labelbox(900,252,590,95,'СИЛОВОЕ РАСПРЕДЕЛЕНИЕ','Предохранители, кабели, контакторы — по расчёту',tag='НЕ ПОДТВЕРЖДЕНО')
 line(390,300,472,300,'red',5);line(809,300,900,300,'red',5)
 labelbox(95,472,420,85,'МОТОРНЫЕ КОНТРОЛЛЕРЫ','4 × BLDC-драйвер + 4 × TB6600')
 labelbox(595,472,420,85,'ЛОГИКА И ДАТЧИКИ','DC-DC + Mega / свет / серво')
 labelbox(1095,472,395,85,'БОРТОВОЙ КОМПЬЮТЕР','Питание и отключение уточнить')
 line(1188,347,1188,405,'red',4);line(305,405,1188,405,'red',4)
 for x in (305,805):line(x,405,x,472,'red',4);dot(x,405,'red')
 line(1290,405,1290,472,'red',3,[6,5]);line(1188,405,1290,405,'red',3,[6,5]);dot(1188,405,'red')
 txt(120,588,'ЧТО НЕОБХОДИМО ПОДТВЕРДИТЬ ДО МОНТАЖА',18,'cyan',True)
 checks=[
  ('01','Силовая цепь и E-STOP','Физический останов должен безопасно отключать тягу и руление; схема и компоненты проверяются.'),
  ('02','Преобразователи питания','Напряжение заряженной 12S может достигать 43,8 В; старый XL4015 до 36 В нельзя подключать напрямую.'),
  ('03','Цепи 5 В и USB','Не соединяйте источники 5 В без анализа обратной подпитки; метод развязки определяется оборудованием.'),
  ('04','Кабели, земли, уровни','Общие опорные земли сигналов, силовые возвраты, RC522 3,3 В, защита и изоляция — по реальной схеме.'),
 ]
 for i,(n,t,b) in enumerate(checks):
  y=631+i*76;box(95,y,1395,62,'panel','stroke',7);txt(114,y+12,n,15,'cyan',True);txt(159,y+10,t,17,'white',True);txt(500,y+12,b,14,'sub')
 note(95,943,1395,40,'ИСТОЧНИКИ: docs/motor_modules_datasheet.md + firmware/motor_dual_module и sensor_module (Zapret fb912e8)',[])
 c.showPage()

if __name__=='__main__':
 OUT.mkdir(parents=True,exist_ok=True);(OUT/'png').mkdir(exist_ok=True)
 p=OUT/'BULKA_v1_электроника_схемы.pdf';c=canvas.Canvas(str(p),pagesize=(W,H),pageCompression=1)
 c.setTitle('BULKA_v1 — схемы электроники, справочная редакция');page1();page2();page3();page4();c.save()
 doc=pymupdf.open(str(p))
 for i,page in enumerate(doc):
  pix=page.get_pixmap(matrix=pymupdf.Matrix(1.5,1.5),alpha=False)
  pix.save(str(OUT/'png'/f'{i+1:02d}_{["sistema","motor_fw30","datchiki_fw5","pitanie"][i]}.png'))
 print(f'{len(doc)} pages: {p}')
