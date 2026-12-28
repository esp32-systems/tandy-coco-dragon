#!/usr/bin/env python3
# *******************************************************************************************
# *******************************************************************************************
#
#       Name :      machine.py
#       Purpose :   What belongs to the CoCo in control.py.
#       Date :      27th December 2026
#       Author :    Paul Robson (paul@robsons.org.uk) and claude.ai
#
# *******************************************************************************************
# *******************************************************************************************
#
#       control.py is the same in every emulator. The settings, and what they do, are at its start.
#
# *******************************************************************************************
# *******************************************************************************************

from control import *

NAME = "the CoCo"
GREETING = "COCOCONTROL"
ROMS = "tandy-coco-dragon"
HAS = "cart tape rewind turbo sound network profile regs load type joy screen"
FRAME_RATE = 14318180 / 16 / (262 * 57)   # 59.92 frames a second, for the CoCo. The Dragon is 49.97
REGISTERS = [ "A","B","X","Y","U","S","DP","CC","PC" ]
FLAGS = ("CC","EFHINZVC")
JOYSTICK = { "left":1,"right":2,"up":4,"down":8,"fire":16 }
DRIVES = { "0":"0","1":"1","2":"2","3":"3" }
CART_WORD = "CARTRIDGE"

MODELS = [ "coco2","dragon32","dragon64","coco3" ]                                                      # coco_machine.h's order

def ScreenLines(link):
    d = ReadMemory(link,0x400,512)
    return [ "".join("#" if c & 0x80 else chr(((c & 0x3F) ^ 0x20) + 0x20) for c in d[y * 32:y * 32 + 32]).rstrip() for y in range(16) ]

@Command("reset [model]","turn it off and on, perhaps as another : coco2, coco3, dragon32 or dragon64",words = (0,1))
def ResetCommand(link,storage,words,args):
    if words and words[0].lower() not in MODELS: raise ControlError("reset [" + " | ".join(MODELS) + "]")
    link.Command("RESET",*[ str(MODELS.index(w.lower())) for w in words ])

@Command("resetkey","press the reset button","input")
def ResetkeyCommand(link,storage,words,args):
    link.Command("RESETKEY")
