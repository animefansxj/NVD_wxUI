#################################################
#   NowVideo AppUI Builder Class & Functions    #
#            by af_xj@hotmail.com               #
#                Rev 20261201A                  #
#            (C) 25' 26' NowVideo               #
#             Default License: GPL              #
#  -------------------------------------------  #
#  If this source code is subject to a          #
#  separately negotiated license agreement,     #
#  copies of the source code shall be governed  #
#  by the terms of that agreement. Otherwise,   #
#  it shall be licensed under the default       #
#  agreement set forth above.                   #
#################################################


import wx
import wx.dataview
import wx.lib.inspection
import uuid
import sys
import datetime
import time
import pyperclip
from typing import Any
from enum import Enum

DATETIMEFORMAT = "%Y-%m-%d %H:%M:%S"
COLOR = {
    'LOG': {
        'INFO': {
            'BG': "#FFFFFF",
            'FG': "#0055C5"
        },
        'WARN': {
            'BG': "#FFFFFF",
            'FG': "#BE9200"
        },
        'ERRO': {
            'BG': "#FFFFFF",
            'FG': "#C90043"
        },
        'SUCC': {
            'BG': "#FFFFFF",
            'FG': "#00B45A"
        },
        'DEBG': {
            'BG': "#FFFFFF",
            'FG': "#8A4300"
        }
    },
    'STATUS_BAR': {
        'RADY': {
            'BG': "#000000",
            'FG': "#FFFFFF"
        },
        'RUNG': {
            'BG': "#38C0FF",
            'FG': "#002B3F"
        },
        'WARN': {
            'BG': "#FFD23D",
            'FG': "#4A3900"
        },
        'FAIL': {
            'BG': "#FF3737",
            'FG': "#4C0000"
        },
        'SUCC': {
            'BG': "#3BFF6C",
            'FG': "#004C13"
        }
    }
}

SVG = {
    'REFRESH': '''
        <svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" preserveAspectRatio="xMidYMid" width="140" height="140">
          <path d="M122.734,57.380 C124.848,80.005 113.968,102.856 93.000,114.962 C72.032,127.067 46.803,125.064 28.266,111.921 " stroke="{COLOR}" stroke-width="16px" fill="none" fill-rule="evenodd" />
          <path d="M5.266,70.620 C3.152,47.995 14.032,25.144 35.000,13.038 C55.968,0.933 81.197,2.936 99.734,16.079 "  stroke="{COLOR}" stroke-width="16px" fill="none" fill-rule="evenodd" />
          <path d="M56.994,101.792 L24.783,134.003 L12.993,90.002 L56.994,101.792 Z" fill="{COLOR}" fill-rule="evenodd" />
          <path d="M71.006,26.208 L103.217,-6.003 L115.007,37.998 L71.006,26.208 Z" fill="{COLOR}" fill-rule="evenodd" />
        </svg>
    ''',
    'POINT': '''
        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16">
            <circle cx="8" cy="8" r="8" fill="{COLOR}" />
        </svg>
    '''
}

class ConstDefs(Enum):
    # CtrlID
    #  03 -- ListView
    #  04 -- LogView
    #  05 -- StatusBar
    # SubID
    #  (ListView) 1 -- Col
    #  (LogView)  1 -- Urgency
    LISTVIEW_COL_TYPE_TEXT = 0x0311
    LISTVIEW_COL_TYPE_TOGGLE = 0x0312
    LISTVIEW_COL_TYPE_PROGRESS = 0x0313
    LOGVIEW_URGENCY_INFO = 0x0411
    LOGVIEW_URGENCY_WARN = 0x0412
    LOGVIEW_URGENCY_ERRO = 0x0413
    LOGVIEW_URGENCY_SUCC = 0x0414
    LOGVIEW_URGENCY_DEBG = 0x0415
    LOGVIEW_SCROLL_NONE = 0x421
    LOGVIEW_SCROLL_FORCE = 0x422
    LOGVIEW_SCROLL_AUTO = 0x423
    STATUSBAR_STATUS_RADY = 0x0511
    STATUSBAR_STATUS_RUNG = 0x0512
    STATUSBAR_STATUS_WARN = 0x0513
    STATUSBAR_STATUS_FAIL = 0x0514
    STATUSBAR_STATUS_SUCC = 0x0515
    STICKER_SWAP_INDICATOR_AUTO = 0x611
    STICKER_SWAP_INDICATOR_SHOW = 0x612
    STICKER_SWAP_INDICATOR_HIDE = 0X613


def SelfCapture(Parent:wx.Window,ImageFormat:int=wx.BITMAP_TYPE_PNG,Filename:str|None=None):
    if(Filename):
        ImageFile = Filename
        Format = ImageFormat
    else:
        FileDialog = wx.FileDialog(Parent,"Save File",wildcard="Bitmap(*.bmp)|*.bmp|PNG Image(*.png)|*.png|Webp Image(*.webp)|*.webp|JPEG Image(*.jpg)|*.jpg",style=wx.FD_SAVE|wx.FD_OVERWRITE_PROMPT)
        if(FileDialog.ShowModal() == wx.ID_CANCEL):
            return None
        ImageFile = FileDialog.GetPath()
        Extension = ImageFile[ImageFile.rfind('.')+1:]
        match(Extension.lower()):
            case "bmp":
                Format = wx.BITMAP_TYPE_BMP
            case "png":
                Format = wx.BITMAP_TYPE_PNG
            case "webp":
                Format = wx.BITMAP_TYPE_WEBP
            case "jpg":
                Format = wx.BITMAP_TYPE_JPEG
            case "jpeg":
                Format = wx.BITMAP_TYPE_JPEG
            case _:
                Format = ImageFormat

    Rect = Parent.GetRect()
    Position = Rect.GetPosition()
    Size = Rect.GetSize()
    Image = wx.Bitmap(Size.Width,Size.Height)
    sDC = wx.ScreenDC()
    mDC = wx.MemoryDC()
    time.sleep(0.5)
    mDC.SelectObject(Image)
    mDC.Blit(0,0,Size.Width,Size.Height,sDC,Position.x,Position.y)
    mDC.SelectObject(wx.NullBitmap)
    try:
        Image.ConvertToImage().SaveFile(ImageFile,Format)
        return ImageFile
    except:
        print(f"[X] | {sys._getframe().f_code.co_name}: Unable to save file: {ImageFile}")
        return None

class ListView:
    #class Cell:
    #    Name: str|None
    #    Value: int|bool|str
    #
    #    def __init__(self,CellName:str|None,CellValue:int|bool|str):
    #        self.Name = CellName
    #        self.Value = CellValue

    class Col:
        __Top: wx.Window
        __Parent: wx.dataview.DataViewListCtrl
        UUID: uuid.UUID
        Index: int
        Name: str
        Type: int
        Width: int|None

        def __init__(self,Parent:wx.dataview.DataViewListCtrl,ColIndex:int,ColName:str,ColType:int,ColWidth:int|None=None):
            self.__Top = Parent.GetTopLevelParent()
            self.__Parent = Parent
            self.UUID = uuid.uuid4()
            self.Index = ColIndex
            self.Name = ColName
            self.Type = ColType
            if(ColWidth):
                self.Width = ColWidth
            else:
                self.Width = wx.dataview.DVC_DEFAULT_WIDTH

            match ColType:
                case ConstDefs.LISTVIEW_COL_TYPE_TEXT:
                    self.__Parent.AppendColumn(wx.dataview.DataViewColumn(self.Name,wx.dataview.DataViewTextRenderer(),ColIndex,self.__Top.FromDIP(self.Width)))
                case ConstDefs.LISTVIEW_COL_TYPE_TOGGLE:
                    self.__Parent.AppendColumn(wx.dataview.DataViewColumn(self.Name,wx.dataview.DataViewToggleRenderer(mode=wx.dataview.DATAVIEW_CELL_ACTIVATABLE),ColIndex,self.__Top.FromDIP(self.Width)))
                case ConstDefs.LISTVIEW_COL_TYPE_PROGRESS:
                    self.__Parent.AppendColumn(wx.dataview.DataViewColumn(self.Name,wx.dataview.DataViewProgressRenderer(),ColIndex,self.__Top.FromDIP(self.Width)))

    class Row:
        __Parent: wx.dataview.DataViewListCtrl
        UUID: uuid.UUID
        Index: int
        Name: str|None
        Cells: list

        def __init__(self,Parent:wx.dataview.DataViewListCtrl,RowIndex:int,RowValues:list,RowName:str|None=None):
            self.__Parent = Parent
            self.UUID = uuid.uuid4()
            self.Name = RowName
            self.Cells = RowValues
            # 判断 RowIndex 的合法性
            if((RowIndex >=0) and (RowIndex <= self.__Parent.GetItemCount())):
                self.Index = RowIndex
            else:
                self.Index = self.__Parent.GetItemCount()

        def Append(self):
            self.Index = self.__Parent.GetItemCount()
            self.__Parent.AppendItem(self.Cells)

        def SetCell(self,ColIndex:int,Value) -> bool:
            if(ColIndex >= 0 and ColIndex < len(self.Cells)):
                self.Cells[ColIndex] = Value
                self.__Parent.SetValue(Value,self.Index,ColIndex)
                return True
            return False

        def IsValueMatched(self,ColIndex:int,Value) -> bool:
            if(ColIndex >= 0 and ColIndex < len(self.Cells)):
                if(self.Cells[ColIndex] == Value):
                    return True
            return False

    __Top: wx.Window
    __Parent: wx.Window
    Cols: list[Col]
    Rows: list[Row]
    # this: last appended of modified row and col index [rowIndex,colIndex]
    this: list[int,int]
    Body: wx.dataview.DataViewListCtrl

    def __init__(self,Parent:wx.Window,Position:wx.Point=wx.DefaultPosition,Size:wx.Size=wx.DefaultSize):
        self.__Top = Parent.GetTopLevelParent()
        self.__Parent = Parent
        self.Body = wx.dataview.DataViewListCtrl(self.__Parent,size=self.__Top.FromDIP(Size),style=wx.dataview.DV_ROW_LINES)
        self.Cols = []
        self.Rows = []
        self.this = [0,0]

    def AppendCol(self,Header:str):
        ParamList = Header.split(':')
        ParamCount = len(ParamList)
        # 每列至少有 ColName 及 ColType 两个列参数,Width为可选参数
        if(ParamCount >= 2):
            ColName = ParamList[0]
            ColType = ParamList[1]
            ColWidth = None

            match ColType:
                case "text":
                    ColType = ConstDefs.LISTVIEW_COL_TYPE_TEXT
                case "toggle":
                    ColType = ConstDefs.LISTVIEW_COL_TYPE_TOGGLE
                case "progress":
                    ColType = ConstDefs.LISTVIEW_COL_TYPE_PROGRESS
                case _:
                    ColType = None
                    print("[X] | List::AppendCol: \"" + Header + "\" ColType Err,Skiped.")

            # 如果存在第三个列参数
            if(ParamCount > 2):
                if(ParamList[2].isdecimal()):
                    ColWidth = int(ParamList[2])

            # 全部通过检查后创建列并将其加入数组
            if(ColType):
                self.Cols.append(self.Col(self.Body,len(self.Cols),ColName,ColType,ColWidth))
        else:
            print("[X] | List::AppendCol: \"" + Header + "\" Params not enough,Skiped.")

    def SetCols(self,Headers:str):
        # Exsample: "ColName:Type:Width|ColName:Type:Width|ColName:Type:Width"
        # 按|分割列
        for i in Headers.split('|'):
            self.AppendCol(i)

    def AppendRow(self,RowValues:list,RowName:str|None=None):
        self.Rows.append(self.Row(self.Body,len(self.Rows),RowValues,RowName))
        self.this = [len(self.Rows)-1,0]
        self.Rows[self.this[0]].Append()

    def GetCurrentCoordinates(self) -> tuple:
        return tuple(self.this)

    def GetColUUIDs(self) -> list:
        ColUUIDs = []
        for i in self.Cols:
            ColUUIDs.append(i.UUID)
        return ColUUIDs

    def GetColIndexByUUID(self,ColUUID:uuid.UUID) -> int:
        for i in self.Cols:
            if(i.UUID == ColUUID):
                return i.Index
        return -1

    def GetColIndexByName(self,ColName:str) -> int:
        ColIndexList = []
        for i in self.Cols:
            if(i.Name == ColName):
                ColIndexList.append(i.Index)
        return ColIndexList

    def GetRowIndexByUUID(self,RowUUID:uuid.UUID) -> int:
        for i in self.Rows:
            if(i.UUID == RowUUID):
                return i.Index
        return -1

    def GetRowIndexByName(self,RowName:str) -> list:
        RowIndexList = []
        for i in self.Rows:
            if(i.Name == RowName):
                RowIndexList.append(i.Index)
        return RowIndexList

    def GetRowIndexByValue(self,CellValue,ColIndex:int=0) -> list:
        RowIndexList = []
        for i in range(len(self.Rows)):
            if self.Rows[i].IsValueMatched(ColIndex,CellValue):
                RowIndexList.append(i)
        return RowIndexList

    def SetValueByIndex(self,CellValue,RowIndex:int=-1,ColIndex:int=0) -> bool:
        # 检查参数有效性
        if((RowIndex >= 0) and (RowIndex < len(self.Rows))):
            if(self.Rows[RowIndex].SetCell(ColIndex,CellValue)):
                self.this = [RowIndex,ColIndex]
                return True
        return False

    def SetValueByUUID(self,CellValue,RowUUID:uuid.UUID,ColUUID:uuid.UUID) -> bool:
        RowIndex = self.GetRowIndexByUUID(RowUUID)
        ColIndex = self.GetColIndexByUUID(ColUUID)
        # 如果能够找到UUID对应的行和列
        if((RowIndex >= 0) and (ColIndex >= 0)):
            return self.SetValueByIndex(CellValue,RowIndex,ColIndex)
        return False


class LogView:

    class Row:
        __Parent: wx.ListCtrl
        UUID: uuid.UUID
        Index: int
        Urgency: int
        Type: str
        DateTime: datetime.datetime
        Source: str
        Message: str
        Continued: bool

        def __init__(self,Parent:wx.ListCtrl,RowIndex:int,Urgency:int,Source:str|None,Message:str,DateTimeFormat:str,Scroll:bool=True,MessageOnly:bool=False):
            self.__Parent = Parent
            self.UUID = uuid.uuid4()
            self.Index = RowIndex
            self.Urgency = Urgency
            self.DateTime = datetime.datetime.now()
            self.Message = Message

            match(self.Urgency):
                case ConstDefs.LOGVIEW_URGENCY_WARN:
                    self.Type = "WARN"
                case ConstDefs.LOGVIEW_URGENCY_ERRO:
                    self.Type = "ERRO"
                case ConstDefs.LOGVIEW_URGENCY_SUCC:
                    self.Type = "SUCC"
                case ConstDefs.LOGVIEW_URGENCY_DEBG:
                    self.Type = "DEBG"
                case _:
                    self.Type = "INFO"
            
            if((not MessageOnly) and (not Source)):
                self.Source = "Unknow"
            else:
                self.Source = Source

            if(MessageOnly):
                self.Continued = True
                self.__Parent.Append(['','','',self.Message])
            else:
                self.Continued = False
                self.__Parent.Append([self.Type,self.DateTime.strftime(DateTimeFormat),self.Source,self.Message])

            if(Scroll):
                self.__Parent.EnsureVisible(self.Index)

        def Color(self,Colors:dict):
            self.__Parent.SetItemTextColour(self.Index,wx.Colour(Colors['FG']))
            self.__Parent.SetItemBackgroundColour(self.Index,wx.Colour(Colors['BG']))

    __Top: wx.Window
    __Parent: wx.Window
    DateTimeFormat: str
    Rows: list[Row]
    this: int
    Body: wx.ListCtrl
    Colors: dict
    ScrollMode: int
    __Scroll: bool

    def __init__(self,Parent:wx.Window,Position:wx.Point=wx.DefaultPosition,Size:wx.Size=wx.DefaultSize):
        self.__Top = Parent.GetTopLevelParent()
        self.__Parent = Parent
        self.Body = wx.ListCtrl(self.__Parent,wx.ID_ANY,size=self.__Top.FromDIP(Size),style=wx.LC_REPORT)
        self.DateTimeFormat = DATETIMEFORMAT
        self.ScrollMode = ConstDefs.LOGVIEW_SCROLL_NONE
        self.__Scroll = False
        self.Body.InsertColumn(0,"Lv",wx.LIST_FORMAT_CENTER,width=self.__Top.FromDIP(50))
        self.Body.InsertColumn(1,"Time",width=self.__Top.FromDIP(140))
        self.Body.InsertColumn(2,"Source",width=self.__Top.FromDIP(70))
        self.Body.InsertColumn(3,"Message",width=self.__Top.FromDIP(500))
        self.Rows = []
        self.Colors = {
            ConstDefs.LOGVIEW_URGENCY_INFO: {
                'BG': COLOR['LOG']['INFO']['BG'],
                'FG': COLOR['LOG']['INFO']['FG']
            },
            ConstDefs.LOGVIEW_URGENCY_WARN: {
                'BG': COLOR['LOG']['WARN']['BG'],
                'FG': COLOR['LOG']['WARN']['FG']
            },
            ConstDefs.LOGVIEW_URGENCY_ERRO: {
                'BG': COLOR['LOG']['ERRO']['BG'],
                'FG': COLOR['LOG']['ERRO']['FG']
            },
            ConstDefs.LOGVIEW_URGENCY_SUCC: {
                'BG': COLOR['LOG']['SUCC']['BG'],
                'FG': COLOR['LOG']['SUCC']['FG']
            },
            ConstDefs.LOGVIEW_URGENCY_DEBG: {
                'BG': COLOR['LOG']['DEBG']['BG'],
                'FG': COLOR['LOG']['DEBG']['FG']
                }
        }
        self.this = 0

    # 追加带有优先级,日期,来源的日志信息
    def Log(self,Urgency:int,Source:str,Message:str,Color:bool=True):
        self.Rows.append(self.Row(self.Body,len(self.Rows),Urgency,Source,Message,self.DateTimeFormat,self.__Scroll,False))
        self.this = len(self.Rows)-1
        if(Color):
            if Urgency in ConstDefs:
                self.Rows[self.this].Color(self.Colors[Urgency])

    # 在上一条日志下方追加相同色彩,无优先级,日期和来源的日志信息
    def Append(self,Message:str,Color:bool=True):
        self.Rows.append(self.Row(self.Body,len(self.Rows),self.Rows[self.this].Urgency,None,Message,self.DateTimeFormat,self.__Scroll,True))
        self.this = len(self.Rows)-1
        if(Color):
            self.Rows[self.this].Color(self.Colors[self.Rows[self.this].Urgency])

    def SetColors(self,Urgency:int,FGColor:str|None=None,BGColor:str|None=None):
        if(Urgency in ConstDefs):
            if(FGColor):
                self.Colors[Urgency]['FG'] = FGColor
            if(BGColor):
                self.Colors[Urgency]['BG'] = BGColor

    def SetDateTimeFormat(self,Format:str):
        self.DateTimeFormat = Format

    def SetTitles(self,Title:dict={'Urgency':"Lv",'DateTime':"Time",'Source':"Source",'Message':"Message"}):
        if 'Urgency' in Title:
            Column = self.Body.GetColumn(0)
            Column.SetText(Title['Urgency'])
            self.Body.SetColumn(0,Column)
        if 'DateTime' in Title:
            Column = self.Body.GetColumn(1)
            Column.SetText(Title['DateTime'])
            self.Body.SetColumn(1,Column)
        if 'Source' in Title:
            Column = self.Body.GetColumn(2)
            Column.SetText(Title['Source'])
            self.Body.SetColumn(2,Column)
        if 'Message' in Title:
            Column = self.Body.GetColumn(3)
            Column.SetText(Title['Message'])
            self.Body.SetColumn(3,Column)

    def SetColumnsWidth(self,Width:dict={'Urgency':50,'DateTime':140,'Source':70,'Message':500}):
        if 'Urgency' in Width:
            self.Body.SetColumnWidth(0,self.__Top.FromDIP(Width['Urgency']))
        if 'DateTime' in Width:
            self.Body.SetColumnWidth(1,self.__Top.FromDIP(Width['DateTime']))
        if 'Source' in Width:
            self.Body.SetColumnWidth(2,self.__Top.FromDIP(Width['Source']))
        if 'Message' in Width:
            self.Body.SetColumnWidth(3,self.__Top.FromDIP(Width['Message']))

    def JugementScroll(self,Event):
        if(self.Body.IsVisible(self.Body.GetItemCount()-1)):
            self.__Scroll = True
        else:
            self.__Scroll = False
        Event.Skip()

    def SetScroll(self,ScrollMode:int):
        match(ScrollMode):
            case ConstDefs.LOGVIEW_SCROLL_AUTO:
                self.ScrollMode = ScrollMode
                self.__Scroll = True
                self.Body.EnsureVisible(self.Body.GetItemCount()-1)
                self.Body.Bind(wx.EVT_SCROLLWIN,self.JugementScroll)
                self.Body.Bind(wx.EVT_MOUSEWHEEL,self.JugementScroll)
            case ConstDefs.LOGVIEW_SCROLL_FORCE:
                self.ScrollMode = ScrollMode
                self.__Scroll = True
                self.Body.EnsureVisible(self.Body.GetItemCount()-1)
                self.Body.Unbind(wx.EVT_SCROLLWIN)
                self.Body.Unbind(wx.EVT_MOUSEWHEEL)
            case ConstDefs.LOGVIEW_SCROLL_NONE:
                self.__Scroll = False
                self.ScrollMode = ScrollMode
                self.Body.Unbind(wx.EVT_SCROLLWIN)
                self.Body.Unbind(wx.EVT_MOUSEWHEEL)
            case _:
                print(f"[X] | {sys._getframe().f_code.co_name}: Wrong parameter provided.")

    def Clear(self):
        self.this = 0
        self.Rows = []
        self.Body.DeleteAllItems()

    def FetchAll(self,Textualization:bool=False) -> list[dict]|None:
        if(len(self.Rows) > 0):
            _Result = []
            for _Row in self.Rows:
                _Result.append(
                    {
                        'Urgency': _Row.Type if Textualization else _Row.Urgency,
                        'Time': _Row.DateTime.strftime(self.DateTimeFormat) if Textualization else _Row.DateTime,
                        'Source': _Row.Source,
                        'Message': _Row.Message,
                        'Continued': _Row.Continued
                    }
                )
            return _Result
        else:
            return None


class StatusBar:
    __Top: wx.Window
    __Window: wx.Window
    __Parent: wx.Window
    Body: wx.Panel
    Position: wx.Point
    Size: wx.Size
    Texts: dict
    Sizer_Main: wx.BoxSizer
    Element_Text: wx.StaticText
    Colors: dict
    Status: int
    Font: wx.Font
    LeftPadding: int

    def __init__(self,Window:wx.Window,Parent:wx.Window,Height:int|None=None):
        self.__Top = Parent.GetTopLevelParent()
        self.__Window = Window
        self.__Parent = Parent
        if(Height):
            self.Size = wx.Size(self.__Window.GetClientSize().Width,self.__Top.FromDIP(Height))
        else:
            self.Size = wx.Size(self.__Window.GetClientSize().Width,self.__Top.FromDIP(24))
        self.Position = wx.Point(0,self.__Window.GetClientSize().Height - self.Size.Height)
        self.Colors = {
            ConstDefs.STATUSBAR_STATUS_RADY: {
                'BG': COLOR['STATUS_BAR']['RADY']['BG'],
                'FG': COLOR['STATUS_BAR']['RADY']['FG'],
            },
            ConstDefs.STATUSBAR_STATUS_RUNG: {
                'BG': COLOR['STATUS_BAR']['RUNG']['BG'],
                'FG': COLOR['STATUS_BAR']['RUNG']['FG'],
            },
            ConstDefs.STATUSBAR_STATUS_WARN: {
                'BG': COLOR['STATUS_BAR']['WARN']['BG'],
                'FG': COLOR['STATUS_BAR']['WARN']['FG'],
            },
            ConstDefs.STATUSBAR_STATUS_FAIL: {
                'BG': COLOR['STATUS_BAR']['FAIL']['BG'],
                'FG': COLOR['STATUS_BAR']['FAIL']['FG'],
            },
            ConstDefs.STATUSBAR_STATUS_SUCC: {
                'BG': COLOR['STATUS_BAR']['SUCC']['BG'],
                'FG': COLOR['STATUS_BAR']['SUCC']['FG'],
            }
        }
        self.Texts = {
            ConstDefs.STATUSBAR_STATUS_RADY: "Ready",
            ConstDefs.STATUSBAR_STATUS_RUNG: "Running",
            ConstDefs.STATUSBAR_STATUS_WARN: "Warning",
            ConstDefs.STATUSBAR_STATUS_FAIL: "Failed",
            ConstDefs.STATUSBAR_STATUS_SUCC: "Successed"
        }
        self.Status = ConstDefs.STATUSBAR_STATUS_RADY
        self.LeftPadding = 10
        self.Font = wx.Font(12,wx.FONTFAMILY_DEFAULT,wx.FONTSTYLE_NORMAL,wx.FONTWEIGHT_NORMAL,faceName="SimHei")
        self.Body = wx.Panel(self.__Parent,wx.ID_ANY,self.Position,self.__Top.FromDIP(self.Size))
        self.Sizer_Main = wx.BoxSizer(wx.HORIZONTAL)
        self.Element_Text = wx.StaticText(self.Body,wx.ID_ANY,self.Texts[self.Status])
        self.Element_Text.SetFont(self.Font)
        self.Body.SetBackgroundColour(self.Colors[self.Status]['BG'])
        self.Element_Text.SetForegroundColour(self.Colors[self.Status]['FG'])
        self.Sizer_Main.AddSpacer(self.__Top.FromDIP(self.LeftPadding))
        self.Sizer_Main.Add(self.Element_Text,1,wx.ALIGN_CENTER,self.__Top.FromDIP(4))
        self.Body.SetSizer(self.Sizer_Main)
        self.Body.Layout()

    # 更新文字及背景
    def Update(self):
        self.Element_Text.SetLabel(self.Texts[self.Status])
        self.Element_Text.SetFont(self.Font)
        self.Element_Text.SetForegroundColour(self.Colors[self.Status]['FG'])
        self.Body.SetSize(self.Size)
        self.Body.SetBackgroundColour(self.Colors[self.Status]['BG'])
        self.Element_Text.Refresh()
        self.Element_Text.Update()
        self.Body.Refresh()
        self.Body.Update()

    # 变更状态
    def SetStatus(self,Status:int):
        Set = False
        match Status:
            case ConstDefs.STATUSBAR_STATUS_RADY:
                self.Status = ConstDefs.STATUSBAR_STATUS_RADY
                Set = True
            case ConstDefs.STATUSBAR_STATUS_RUNG:
                self.Status = ConstDefs.STATUSBAR_STATUS_RUNG
                Set = True
            case ConstDefs.STATUSBAR_STATUS_WARN:
                self.Status = ConstDefs.STATUSBAR_STATUS_WARN
                Set = True
            case ConstDefs.STATUSBAR_STATUS_FAIL:
                self.Status = ConstDefs.STATUSBAR_STATUS_FAIL
                Set = True
            case ConstDefs.STATUSBAR_STATUS_SUCC:
                self.Status = ConstDefs.STATUSBAR_STATUS_SUCC
                Set = True
        if(Set):
            self.Update()


    # 设置状态对应的显示文字
    def SetTexts(self,Texts:dict={'READY':"Ready",'RUNNING':"Running",'WARNING':"Warning",'FAILED':"Failed",'SUCCESSED':"Successed"}):
        if 'READY' in Texts:
            self.Texts[ConstDefs.STATUSBAR_STATUS_RADY] = Texts['READY']
        if 'RUNNING' in Texts:
            self.Texts[ConstDefs.STATUSBAR_STATUS_RUNG] = Texts['RUNNING']
        if 'WARNING' in Texts:
            self.Texts[ConstDefs.STATUSBAR_STATUS_WARN] = Texts['WARNING']
        if 'FAILED' in Texts:
            self.Texts[ConstDefs.STATUSBAR_STATUS_FAIL] = Texts['FAILED']
        if 'SUCCESSED' in Texts:
            self.Texts[ConstDefs.STATUSBAR_STATUS_SUCC] = Texts['SUCCESSED']
        self.Update()


    def SetColors(self,Status:int,FGColor:str|None=None,BGColor:str|None=None):
        if Status in ConstDefs:
            if(FGColor):
                self.Colors[Status]['FG'] = FGColor
            if(BGColor):
                self.Colors[Status]['BG'] = BGColor
        self.Update()


    def SetTextFontSize(self,FontSize:int):
        self.Font.SetPointSize(FontSize)
        self.Size.SetHeight(self.Font.GetPointSize()*2)
        self.Body.Layout()


    def SetTextFontName(self,FontName:str):
        self.Font.SetFaceName(FontName)


    # 绑定事件
    def Bind(self,Event:wx.PyEventBinder,Handler:function):
        self.Body.Bind(Event,Handler)
        self.Element_Text.Bind(Event,Handler)


class Debug:
    def wxDebug():
        wx.lib.inspection.InspectionTool().Show()


class Sticker:
    __Top: wx.Window
    __Parent: wx.Window
    __BGColor: wx.Colour
    __SelfSwap:bool
    __SwapIndicatorMode:int
    Body: wx.Panel
    vBox_Main: wx.BoxSizer
    Element_SwapIndicator: wx.StaticBitmap
    Element_Data: wx.StaticText
    Element_Subject: wx.StaticText
    Text_Data: str|list[str]
    Text_Subject: str|list[str]
    Subject_MaxLines: int
    Data_Idx: int|None
    Font_Data: wx.Font
    Font_Subject: wx.Font
    __INDICATOR_SIZE = 6

#生成仪表盘中的单个含背景色的贴条
    def __init__(self,Parent:wx.Window,Position:wx.Point,Size:wx.Size,BGColor:wx.Colour,FontColor:wx.Colour,Data:str|list[str],Subject:str|list[str]|None=None,FontName:str="Tahoma",MainFontSize:int=16,HitsFontSize:int=10):
        if(Data):
            if(isinstance(Data,list)):
                match(len(Data)):
                    case 0:
                        self.Text_Data = ""
                    case 1:
                        self.Text_Data = Data[0]
                    case _:
                        self.Text_Data = Data
            else:
                self.Text_Data = Data
        else:
            self.Text_Data = ""
        if(Subject):
            if(isinstance(Subject,list)):
                match(len(Subject)):
                    case 0:
                        self.Text_Subject = ""
                    case 1:
                        self.Text_Subject = Subject[0]
                    case _:
                        self.Text_Subject = Subject
            else:
                self.Text_Subject = Subject
        else:
            self.Text_Subject = ""

        self.__Top = Parent.GetTopLevelParent()
        self.__Parent = Parent
        self.__BGColor = BGColor
        self.__SwapIndicatorMode = ConstDefs.STICKER_SWAP_INDICATOR_AUTO
        self.Body = wx.Panel(self.__Parent,wx.ID_ANY,Position,self.__Top.FromDIP(Size))
        self.Body.SetBackgroundColour(wx.Colour(BGColor))
        self.vBox_Main = wx.BoxSizer(wx.VERTICAL)
        self.Subject_MaxLines = 0
        match(self.Text_Subject):
            case str():
                self.Subject_MaxLines = len(self.Text_Subject.splitlines())
            case list():
                for line in self.Text_Subject:
                    if(len(line.splitlines()) > self.Subject_MaxLines):
                        self.Subject_MaxLines = len(line.splitlines())

        #self.Element_SwapIndicator = wx.StaticBitmap(self.Body,wx.ID_ANY,wx.Image(cairosvg.svg2png(SVG['REFRESH'].encode("utf-8"),output_width=self.__Top.FromDIP(16),output_height=self.__Top.FromDIP(16))))
        self.Element_SwapIndicator = wx.StaticBitmap(
            self.Body,
            wx.ID_ANY,
            wx.BitmapBundle.FromSVG(
                SVG['POINT'].replace("{COLOR}",f"#{((int(f"0x{self.__BGColor.GetAsString(wx.C2S_HTML_SYNTAX)[1:]}",16))^0xFFFFFF):06X}").encode("utf-8"),
                (self.__INDICATOR_SIZE,self.__INDICATOR_SIZE)
            )
        )
        self.Font_Data = wx.Font(MainFontSize,wx.FONTFAMILY_MODERN,wx.FONTSTYLE_NORMAL,wx.FONTWEIGHT_NORMAL,False,FontName,wx.FONTENCODING_DEFAULT)
        self.Font_Subject = wx.Font(HitsFontSize,wx.FONTFAMILY_MODERN,wx.FONTSTYLE_NORMAL,wx.FONTWEIGHT_NORMAL,False,FontName,wx.FONTENCODING_DEFAULT)

        match(self.Text_Data):
            case list():
                self.Element_Data = wx.StaticText(self.Body,label=self.Text_Data[0])
                self.Data_Idx = 0
            case _:
                self.Element_Data = wx.StaticText(self.Body,label=self.Text_Data)
                self.Data_Idx = None
                self.Element_SwapIndicator.Hide()
        self.Element_Data.SetFont(self.Font_Data)
        self.Element_Data.SetForegroundColour(FontColor)
        if(self.Subject_MaxLines > 1):
            self.Element_Data.SetPosition(wx.Point(-1,self.__INDICATOR_SIZE+self.__Top.FromDIP(4)))
            self.Element_Data.Center(wx.HORIZONTAL)
        else:
            self.Element_Data.Center(wx.BOTH)
        match(self.Text_Subject):
            case list():
                self.Element_Subject = wx.StaticText(self.Body,label=self.Text_Subject[0])
            case _:
                self.Element_Subject = wx.StaticText(self.Body,label=self.Text_Subject)
        if(isinstance(self.Text_Data,list)):
            self.EnableSwap(True)
            self.__SelfSwap = True
        else:
            self.__SelfSwap = False
        self.Element_Subject.SetFont(self.Font_Subject)
        self.Element_Subject.SetForegroundColour(FontColor)
        self.vBox_Main.Add(self.Element_SwapIndicator,0,wx.ALIGN_RIGHT|wx.RIGHT|wx.TOP,8)
        self.vBox_Main.AddStretchSpacer(1)
        self.vBox_Main.Add(self.Element_Subject,0,wx.LEFT|wx.BOTTOM,4)
        self.Body.SetSizer(self.vBox_Main)
        self.Body.Layout()
        self.Body.Update()

    def SetTextColor(self,FontColor:wx.Colour) -> None:
        self.Element_Data.SetForegroundColour(FontColor)
        self.Element_HintsText.SetForegroundColour(FontColor)

    def SetBGColor(self,BGColor:wx.Colour) -> None:
        self.Body.SetBackgroundColour(wx.Colour(BGColor))
        self.Body.Refresh()
        self.Body.Update()

    def __SetData(self,Text:str) -> None:
        self.Element_Data.SetLabel(Text)
        if(self.Subject_MaxLines > 1):
            self.Element_Data.SetPosition(wx.Point(-1,self.__INDICATOR_SIZE+self.__Top.FromDIP(4)))
            self.Element_Data.Center(wx.HORIZONTAL)
        else:
            self.Element_Data.Center(wx.BOTH)

    def __SetSubject(self,Text:str|None=None) -> None:
        if(Text):
            self.Element_Subject.SetLabel(Text)
        else:
            self.Element_Subject.SetLabel("")

    def GetData(self) -> str|list:
        return self.Text_Data

    def GetCurrentData(self) -> str:
        match(self.Text_Data):
            case list():
                if(self.Data_Idx >= 0 and self.Data_Idx < len(self.Text_Data)):
                    return self.Text_Data[self.Data_Idx]
                else:
                    return ""
            case _:
                return self.Text_Data

    def GetSubject(self) -> str|list:
        return self.Text_Subject

    def GetCurrentSubject(self) -> str:
        if(isinstance(self.Text_Data,list) and isinstance(self.Text_Subject,list)):
            if(self.Data_Idx >= 0 and self.Data_Idx < len(self.Text_Subject)):
                return self.Text_Subject[self.Data_Idx]
            else:
                return ""
        else:
            return self.Text_Subject

    def SetText(self,Data:str|list,Subject:str|list|None=None):
        self.Text_Data = Data
        if(isinstance(self.Text_Data,list)):
            self.__SetData(self.Text_Data[0])
            self.Data_Idx = 0
            if(self.__SwapIndicatorMode == ConstDefs.STICKER_SWAP_INDICATOR_AUTO):
                self.Element_SwapIndicator.Show()
            self.EnableSwap(True)
        else:
            self.__SetData(Data)
            if(self.__SwapIndicatorMode == ConstDefs.STICKER_SWAP_INDICATOR_AUTO):
                self.Element_SwapIndicator.Hide()
            if(self.__SelfSwap):
                self.EnableSwap(False)

        if(Subject):
            self.Text_Subject = Subject
            if(isinstance(self.Text_Subject,list)):
                self.__SetSubject(self.Text_Subject[0])
            else:
                self.__SetSubject(self.Text_Subject)

    def SetSwapIndicatorMode(self,Mode:int):
        match(Mode):
            case ConstDefs.STICKER_SWAP_INDICATOR_AUTO:
                self.__SwapIndicatorMode = ConstDefs.STICKER_SWAP_INDICATOR_AUTO
                if(self.__SelfSwap):
                    self.Element_SwapIndicator.Show()
                else:
                    self.Element_SwapIndicator.Hide()
            case ConstDefs.STICKER_SWAP_INDICATOR_SHOW:
                self.__SwapIndicatorMode = ConstDefs.STICKER_SWAP_INDICATOR_SHOW
                self.Element_SwapIndicator.Show()
            case ConstDefs.STICKER_SWAP_INDICATOR_HIDE:
                self.__SwapIndicatorMode = ConstDefs.STICKER_SWAP_INDICATOR_HIDE
                self.Element_SwapIndicator.Hide()

    def Move(self,Pos:wx.Point) -> None:
        self.Body.SetPosition(Pos)

    def Scale(self,Size:wx.Size) -> None:
        self.Body.SetSize(self.__Top.FromDIP(Size))

    def GetSize(self) -> wx.Size:
        return self.Body.GetSize()

    def Bind(self,Event:wx.PyEventBinder,Handler:function):
        self.Body.Bind(Event,Handler)
        self.Element_Data.Bind(Event,Handler)
        self.Element_Subject.Bind(Event,Handler)
        self.Element_SwapIndicator.Bind(Event,Handler)
        self.__SelfSwap = False

    def Unbind(self,Event:wx.PyEventBinder):
        self.Body.Unbind(Event)
        self.Element_Data.Unbind(Event)
        self.Element_Subject.Unbind(Event)
        self.Element_SwapIndicator.Unbind(Event)

    def ClickCopyAll(self,Event:wx.PyEventBinder,Handler:function=lambda:None):
        self.Body.Bind(Event,lambda Event:(pyperclip.copy(self.GetCurrentSubject() + ": " + self.GetCurrentData()),Handler()))
        self.Element_Data.Bind(Event,lambda Event:(pyperclip.copy(self.GetCurrentSubject() + ": " + self.GetCurrentData()),Handler()))
        self.Element_Subject.Bind(Event,lambda Event:(pyperclip.copy(self.GetCurrentSubject() + ": " + self.GetCurrentData()),Handler()))
        self.Element_SwapIndicator.Bind(Event,lambda Event:(pyperclip.copy(self.GetCurrentSubject() + ": " + self.GetCurrentData()),Handler()))

    def ClickCopyData(self,Event:wx.PyEventBinder,Handler:function=lambda:None):
        self.Body.Bind(Event,lambda Event:(pyperclip.copy(self.GetCurrentData()),Handler()))
        self.Element_Data.Bind(Event,lambda Event:(pyperclip.copy(self.GetCurrentData()),Handler()))
        self.Element_Subject.Bind(Event,lambda Event:(pyperclip.copy(self.GetCurrentData()),Handler()))
        self.Element_SwapIndicator.Bind(Event,lambda Event:(pyperclip.copy(self.GetCurrentData()),Handler()))

    def Swap(self):
        if(isinstance(self.Text_Data,list)):
            if(self.Data_Idx == len(self.Text_Data)-1):
                self.Data_Idx = 0
            else:
                self.Data_Idx += 1
            self.__SetData(self.Text_Data[self.Data_Idx])

            if(isinstance(self.Text_Subject,list)):
                if(self.Data_Idx < len(self.Text_Subject)):
                    self.__SetSubject(self.Text_Subject[self.Data_Idx])
                else:
                    self.__SetSubject()

    def EnableSwap(self,Enable:bool) -> bool:
        if(Enable):
            if(isinstance(self.Text_Data,list)):
                self.Body.Bind(wx.EVT_LEFT_UP,lambda Event:self.Swap())
                self.Element_Data.Bind(wx.EVT_LEFT_UP,lambda Event:self.Swap())
                self.Element_Subject.Bind(wx.EVT_LEFT_UP,lambda Event:self.Swap())
                self.Element_SwapIndicator.Bind(wx.EVT_LEFT_UP,lambda Event:self.Swap())
                self.__SelfSwap = True
                return(True)
        else:
            self.Body.Unbind(wx.EVT_LEFT_UP)
            self.Element_Data.Unbind(wx.EVT_LEFT_UP)
            self.Element_Subject.Unbind(wx.EVT_LEFT_UP)
            self.Element_SwapIndicator.Unbind(wx.EVT_LEFT_UP)
            self.__SelfSwap = False
            return(False)


class AboutDialog:
    __Top: wx.Window
    __Parent: wx.Window
    __DPIScale: float
    __LogoImage: wx.Image
    __LogoBitmap: wx.Bitmap
    Element_AboutDialog: wx.Dialog
    Element_MainPanel: wx.Panel
    Sizer_MainvBox: wx.BoxSizer
    Sizer_NamehBox: wx.BoxSizer
    Sizer_SubtitlehBox: wx.BoxSizer
    Sizer_VersionhBox: wx.BoxSizer
    Sizer_CopyrighthBox: wx.BoxSizer
    Sizer_DetailhBox: wx.BoxSizer
    Sizer_DetailTextvBox: wx.BoxSizer
    Sizer_ButtonhBox: wx.BoxSizer
    Element_ProductName: wx.StaticText
    Element_ProductSubtitle: wx.StaticText
    Element_ProductVersion: wx.StaticText
    Element_ProductCopyright: wx.StaticText
    Element_ProductDetailContainer: wx.Panel
    Element_ProductDetail: wx.TextCtrl
    Element_ButtonOK: wx.Button
    LOGO_MAX_WIDTH = 256
    LOGO_MAX_HEIGHT = 80
    BOX_SIZER_MARGIN_STEPPING = 5
    # 若最终显示的TextCtrl高度过大或过小，调整此值
    DETAIL_HEIGHT_OFFSET = -60
    
    def __init__(self,Parent:wx.Window,Title:str,LogoPath:str|None,LogoScale:float|None,ProductName:str,ProductSubtitle:str,ProductVersion:str,ProductCopyright:str,ProductDetail:str,Size:wx.Size):
        UsedHeight = 0
        self.__Top = Parent.GetTopLevelParent()
        self.__Parent = Parent
        self.__DPIScale = self.__Top.GetDPIScaleFactor()
        self.Element_AboutDialog = wx.Dialog(self.__Parent,wx.ID_ANY,Title,size=self.__Top.FromDIP(Size))
        self.Element_MainPanel = wx.Panel(self.Element_AboutDialog,wx.ID_ANY)
        self.Sizer_MainvBox = wx.BoxSizer(wx.VERTICAL)
        self.Sizer_NamehBox = wx.BoxSizer(wx.HORIZONTAL)
        self.Sizer_SubtitlehBox = wx.BoxSizer(wx.HORIZONTAL)
        self.Sizer_VersionhBox = wx.BoxSizer(wx.HORIZONTAL)
        self.Sizer_CopyrighthBox = wx.BoxSizer(wx.HORIZONTAL)
        self.Sizer_DetailhBox = wx.BoxSizer(wx.HORIZONTAL)
        self.Sizer_DetailTextvBox = wx.BoxSizer(wx.VERTICAL)
        self.Sizer_ButtonhBox = wx.BoxSizer(wx.HORIZONTAL)
        self.Sizer_MainvBox.AddStretchSpacer(self.BOX_SIZER_MARGIN_STEPPING * 2)
        self.Sizer_MainvBox.Add(self.Sizer_NamehBox,2,wx.ALIGN_CENTER)
        self.Sizer_MainvBox.AddStretchSpacer(self.BOX_SIZER_MARGIN_STEPPING * 2)
        self.Sizer_MainvBox.Add(self.Sizer_SubtitlehBox,1,wx.ALIGN_CENTER)
        self.Sizer_MainvBox.Add(self.Sizer_VersionhBox,1,wx.ALIGN_CENTER)
        self.Sizer_MainvBox.Add(self.Sizer_CopyrighthBox,1,wx.ALIGN_CENTER)
        self.Sizer_MainvBox.AddStretchSpacer(self.BOX_SIZER_MARGIN_STEPPING)
        self.Sizer_MainvBox.Add(self.Sizer_DetailhBox,4,wx.ALIGN_CENTER)
        self.Sizer_MainvBox.AddStretchSpacer(self.BOX_SIZER_MARGIN_STEPPING)
        self.Sizer_MainvBox.Add(self.Sizer_ButtonhBox,1,wx.ALIGN_CENTER)
        self.Sizer_MainvBox.AddStretchSpacer(self.BOX_SIZER_MARGIN_STEPPING * 2)

        self.Element_ProductName = wx.StaticText(self.Element_MainPanel,wx.ID_ANY,ProductName)
        self.Element_ProductSubtitle = wx.StaticText(self.Element_MainPanel,wx.ID_ANY,ProductSubtitle)
        self.Element_ProductVersion = wx.StaticText(self.Element_MainPanel,wx.ID_ANY,ProductVersion)
        self.Element_ProductCopyright = wx.StaticText(self.Element_MainPanel,wx.ID_ANY,ProductCopyright)
        self.Element_ProductDetailContainer = wx.Panel(self.Element_MainPanel,wx.ID_ANY)
        self.Element_ProductDetail = wx.TextCtrl(self.Element_ProductDetailContainer,wx.ID_ANY,ProductDetail,style=wx.TE_MULTILINE|wx.TE_READONLY|wx.BORDER_NONE)
        self.Element_ButtonOK = wx.Button(self.Element_MainPanel,wx.ID_ANY,"&OK")

        self.Element_ProductName.SetForegroundColour("#880000")
        self.Element_ProductName.SetFont(wx.Font(24,wx.FONTFAMILY_DEFAULT,wx.FONTSTYLE_NORMAL,wx.FONTWEIGHT_BOLD,False,"SimHei",wx.FONTENCODING_DEFAULT))
        self.Element_ProductSubtitle.SetForegroundColour("#555555")
        self.Element_ProductSubtitle.SetFont(wx.Font(10,wx.FONTFAMILY_DEFAULT,wx.FONTSTYLE_NORMAL,wx.FONTWEIGHT_LIGHT,False,"SimHei",wx.FONTENCODING_DEFAULT))
        self.Element_ProductVersion.SetForegroundColour("#555555")
        self.Element_ProductVersion.SetFont(wx.Font(10,wx.FONTFAMILY_DEFAULT,wx.FONTSTYLE_NORMAL,wx.FONTWEIGHT_LIGHT,False,"SimHei",wx.FONTENCODING_DEFAULT))
        self.Element_ProductCopyright.SetForegroundColour("#555555")
        self.Element_ProductCopyright.SetFont(wx.Font(10,wx.FONTFAMILY_DEFAULT,wx.FONTSTYLE_NORMAL,wx.FONTWEIGHT_LIGHT,False,"SimHei",wx.FONTENCODING_DEFAULT))
        self.Element_ProductDetailContainer.SetBackgroundColour("#2FB6FF")
        self.Element_ProductDetail.SetBackgroundColour(self.Element_MainPanel.GetBackgroundColour())

        # 先取得产品名称控件的最终高度
        UsedHeight = self.Element_ProductName.GetBestSize().GetHeight()

        # 如果调用时指定了要显示Logo
        if(LogoPath):
            try:
                self.__LogoImage = wx.Image()
                self.__LogoImage.LoadFile(LogoPath,wx.BITMAP_TYPE_PNG)
                # 判断图像加载是否成功
                if(self.__LogoImage.IsOk()):
                    # 若调用时定义了预缩放比例，则先执行一次缩放
                    if(LogoScale):
                        self.__LogoImage = self.__LogoImage.Scale(int(self.__LogoImage.Width*LogoScale),int(self.__LogoImage.Height*LogoScale),wx.IMAGE_QUALITY_HIGH)
                    # 判断Logo的高度或宽度是否超出了限制大小
                    if(((self.__LogoImage.Width / (self.LOGO_MAX_WIDTH*self.__DPIScale)) > 1) or ((self.__LogoImage.Height / (self.LOGO_MAX_HEIGHT*self.__DPIScale)) > 1)):
                        # 判断宽度和高度超出限制的比例，若宽度超出更多则通过宽度计算缩放比例，若高度超过更多则通过高度计算错放比例
                        if((self.__LogoImage.Width / (self.LOGO_MAX_WIDTH*self.__DPIScale)) > (self.__LogoImage.Height / (self.LOGO_MAX_HEIGHT*self.__DPIScale))):
                            ScaleRatio = self.LOGO_MAX_WIDTH * self.__DPIScale / self.__LogoImage.Width
                        else:
                            ScaleRatio = self.LOGO_MAX_HEIGHT * self.__DPIScale / self.__LogoImage.Height
                        self.__LogoImage = self.__LogoImage.Scale(int(self.__LogoImage.Width*ScaleRatio),int(self.__LogoImage.Height*ScaleRatio),wx.IMAGE_QUALITY_HIGH)
                    self.__LogoBitmap = wx.Bitmap(self.__LogoImage)
                    self.__LogoBitmap.SetScaleFactor(self.__DPIScale)
                    self.LogoBitmapBundle = wx.BitmapBundle.FromImage(self.__LogoImage)
                    self.Logo = wx.StaticBitmap(self.Element_MainPanel,wx.ID_ANY,self.__LogoBitmap)
                    self.Sizer_NamehBox.AddSpacer(50)
                    self.Sizer_NamehBox.Add(self.Logo,3,wx.ALIGN_CENTER)
                    self.Sizer_NamehBox.AddStretchSpacer()
                    self.Sizer_NamehBox.Add(self.Element_ProductName,2,wx.ALIGN_CENTER)
                    self.Sizer_NamehBox.AddSpacer(50)
                    # 将Logo高度与产品名称控件的高度做比较，取最大值 (UsedHeight=__LogoImage.Height>UsedHeight?__LogoImage.Height:UsedHeight)
                    if(self.__LogoImage.Height > UsedHeight):
                        UsedHeight = self.__LogoImage.Height / self.__DPIScale
                else:
                    self.Sizer_NamehBox.Add(self.Element_ProductName,2,wx.ALIGN_CENTER)
            except BaseException as e:
                print("[X] | Error: [AboutDialog][LoadImage]: " + str(e))
        else:
            self.Sizer_NamehBox.Add(self.Element_ProductName,2,wx.ALIGN_CENTER)


        # 计算TextCtrl以外控件的高度总和，若直接从BoxSizer取会得到错误的高度
        UsedHeight = UsedHeight + \
            self.Element_ProductSubtitle.GetSize().GetHeight() + \
            self.Element_ProductVersion.GetSize().GetHeight() + \
            self.Element_ProductCopyright.GetSize().GetHeight() + \
            self.Element_ButtonOK.GetSize().GetHeight()

        # 使用带底色的Panel作为TextCtrl的底色，保留四边1个像素来绘制TextCtrl的边框
        self.Sizer_DetailTextvBox.Add(self.Element_ProductDetail,1,wx.EXPAND|wx.ALL,1)
        # 如果不使用BoxSizer来布局TextCtrl，会导致Panel尺寸改变后TextCtrl无法增加尺寸
        self.Element_ProductDetailContainer.SetSizer(self.Sizer_DetailTextvBox)
        self.Element_ProductDetailContainer.SetMinSize(self.__Top.FromDIP((int(Size[0]-64),Size[1] - UsedHeight - 50 + self.DETAIL_HEIGHT_OFFSET)))
        self.Element_ProductDetail.SetMinSize(self.__Top.FromDIP((int(Size[0]-64),Size[1] - UsedHeight - 52 + self.DETAIL_HEIGHT_OFFSET)))

        self.Sizer_SubtitlehBox.Add(self.Element_ProductSubtitle,1)
        self.Sizer_VersionhBox.Add(self.Element_ProductVersion,1)
        self.Sizer_CopyrighthBox.Add(self.Element_ProductCopyright,1)
        self.Sizer_DetailhBox.Add(self.Element_ProductDetailContainer,1)
        self.Sizer_ButtonhBox.Add(self.Element_ButtonOK,1)

        self.Element_AboutDialog.Bind(wx.EVT_MENU,lambda Event:Debug.wxDebug(),id=9051)
        self.Element_ButtonOK.Bind(wx.EVT_BUTTON,self.OnClose)

        self.Element_AboutDialog.SetAcceleratorTable(wx.AcceleratorTable([(wx.ACCEL_NORMAL,wx.WXK_F12,9051)]))

        self.Element_AboutDialog.Center()
        self.Element_MainPanel.SetSizer(self.Sizer_MainvBox)
        self.Element_MainPanel.Layout()
        self.Element_MainPanel.Update()

    def Show(self) -> None:
        self.Element_AboutDialog.ShowModal()

    def OnClose(self,Event) -> None:
        # OSX下直接Destory会卡死
        if(wx.Platform == '__WXMAC__'):
            self.Element_AboutDialog.EndModal(0)
        self.Element_AboutDialog.Destroy()

