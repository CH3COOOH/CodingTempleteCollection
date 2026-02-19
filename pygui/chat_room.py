import wx # wxpython


class ChatFrame(wx.Frame):
    def __init__(self):
        super().__init__(
            parent=None,
            title="聊天室",
            size=(600, 500),
            style=wx.DEFAULT_FRAME_STYLE & ~wx.RESIZE_BORDER
        )

        panel = wx.Panel(self)

        # =========================
        # Main Frame
        # =========================
        main_sizer = wx.BoxSizer(wx.VERTICAL)

        # =========================
        # Top: Dialogue Display
        # =========================
        self.chat_display = wx.TextCtrl(
            panel,
            style=wx.TE_MULTILINE
            | wx.TE_READONLY
            | wx.TE_RICH2
            | wx.VSCROLL
        )

        main_sizer.Add(
            self.chat_display,
            proportion=2,
            flag=wx.EXPAND | wx.ALL,
            border=10
        )

        # =========================
        # Bottom: Input Area
        # =========================
        input_sizer = wx.BoxSizer(wx.HORIZONTAL)

        self.input_text = wx.TextCtrl(
            panel,
            style=wx.TE_MULTILINE | wx.VSCROLL
        )

        send_button = wx.Button(
            panel,
            label="提交",
            size=(80, -1)
        )

        input_sizer.Add(
            self.input_text,
            proportion=1,
            flag=wx.EXPAND | wx.RIGHT,
            border=10
        )

        input_sizer.Add(
            send_button,
            proportion=0,
			flag=wx.EXPAND
        )

        main_sizer.Add(
            input_sizer,
            proportion=1,
            flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM,
            border=10
        )

        panel.SetSizer(main_sizer)

        # =========================
        # Event
        # =========================
        send_button.Bind(wx.EVT_BUTTON, self.on_send)

        self.Centre()
        self.Show()

    def on_send(self, event):
        message = self.input_text.GetValue().strip()
        if not message:
            return

        self.chat_display.AppendText(f"我：{message}\n")
        self.input_text.Clear()


class ChatApp(wx.App):
    def OnInit(self):
        ChatFrame()
        return True


if __name__ == "__main__":
    app = ChatApp()
    app.MainLoop()