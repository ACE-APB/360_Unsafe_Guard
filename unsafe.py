import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import random
import math
import time

# 配置文件
APP_TITLE = "360安全卫士 - 极速版"
MAIN_COLOR = "#1BC24A"
BG_COLOR = "#F5F7FA"

# ==================== 手绘图标工具函数 ====================
def draw_shield(canvas, x, y, size=24, color="white"):
    """画盾牌图标"""
    points = [
        x, y - size/2,
        x + size/2, y - size/3,
        x + size/2, y + size/4,
        x, y + size/2,
        x - size/2, y + size/4,
        x - size/2, y - size/3
    ]
    canvas.create_polygon(points, outline=color, fill="", width=2)

def draw_magnifier(canvas, x, y, size=24, color="white"):
    """画放大镜图标"""
    canvas.create_oval(x - size/2, y - size/2, x + size/4, y + size/4, outline=color, width=2)
    canvas.create_line(x + size/4, y + size/4, x + size/2, y + size/2, fill=color, width=2)

def draw_trash(canvas, x, y, size=24, color="white"):
    """画垃圾桶图标"""
    canvas.create_rectangle(x - size/3, y - size/3, x + size/3, y + size/2, outline=color, width=2)
    canvas.create_line(x - size/2, y - size/3, x + size/2, y - size/3, fill=color, width=2)
    canvas.create_line(x - size/4, y - size/2, x + size/4, y - size/2, fill=color, width=2)

def draw_lightning(canvas, x, y, size=24, color="white"):
    """画闪电图标"""
    points = [
        x, y - size/2,
        x - size/3, y,
        x + size/6, y,
        x - size/4, y + size/2,
        x + size/3, y - size/6,
        x - size/6, y - size/6
    ]
    canvas.create_polygon(points, outline=color, fill="", width=2)

def draw_virus(canvas, x, y, size=24, color="white"):
    """画病毒图标"""
    canvas.create_oval(x - size/3, y - size/3, x + size/3, y + size/3, outline=color, width=2)
    # 触角
    for angle in range(0, 360, 45):
        rad = math.radians(angle)
        x1 = x + (size/3) * math.cos(rad)
        y1 = y + (size/3) * math.sin(rad)
        x2 = x + (size/1.8) * math.cos(rad)
        y2 = y + (size/1.8) * math.sin(rad)
        canvas.create_line(x1, y1, x2, y2, fill=color, width=2)

# ==================== 安装向导 ====================
class InstallWizard:
    def __init__(self, root):
        self.root = root
        self.root.title("360不安全卫士 安装向导")
        self.root.geometry("600x420")
        self.root.resizable(False, False)
        self.root.configure(bg="#F5F7FA")

        self.install_path = tk.StringVar(value="C:\\Program Files\\360不安全卫士")
        self.container = tk.Frame(self.root, bg="#F5F7FA")
        self.container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        self.pages = []
        self.create_page_welcome()
        self.create_page_license()
        self.create_page_path()
        self.create_page_install()
        self.create_page_finish()
        self.show_page(0)

    def show_page(self, index):
        for i, page in enumerate(self.pages):
            if i == index:
                page.pack(fill=tk.BOTH, expand=True)
            else:
                page.pack_forget()

    def create_page_welcome(self):
        page = tk.Frame(self.container, bg="#F5F7FA")
        self.pages.append(page)
        tk.Label(page, text="欢迎安装 360 不安全卫士", font=("微软雅黑", 18, "bold"), fg=MAIN_COLOR, bg="#F5F7FA").pack(pady=(30, 10))
        tk.Label(page, text="您的电脑即将获得「最安全」的保护！\n我们保证：安装后您的电脑会变得更加安全。", font=("微软雅黑", 11), fg="#333333", bg="#F5F7FA", justify=tk.CENTER).pack(pady=10)
        
        # 手绘图形代替 emoji
        canvas = tk.Canvas(page, width=200, height=60, bg="#F5F7FA", highlightthickness=0)
        canvas.pack(pady=20)
        draw_shield(canvas, 50, 30, 40, MAIN_COLOR)
        draw_virus(canvas, 100, 30, 40, "#F56C6C")
        draw_lightning(canvas, 150, 30, 40, "#E6A23C")

        tk.Button(page, text="下一步 →", command=lambda: self.show_page(1), font=("微软雅黑", 10, "bold"), bg=MAIN_COLOR, fg="white", relief=tk.FLAT, padx=20, pady=6, cursor="hand2").pack(pady=20)

    def create_page_license(self):
        page = tk.Frame(self.container, bg="#F5F7FA")
        self.pages.append(page)
        tk.Label(page, text="最终用户许可协议", font=("微软雅黑", 16, "bold"), fg=MAIN_COLOR, bg="#F5F7FA").pack(pady=(20, 10))
        license_text = tk.Text(page, height=8, font=("Consolas", 9), bg="white", fg="#333333", relief=tk.SOLID, bd=1, wrap=tk.WORD)
        license_text.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        agreement = """
【360不安全卫士 最终用户许可协议】

1. 您同意放弃所有智商，并承认本软件是您电脑上最好的病毒软件。
2. 您允许本软件在您桌面上创建 999 个快捷方式。
3. 您承诺每次开机时都会高喊三声“360 最棒！”（否则电脑蓝屏）。
4. 本软件可能会占用您 100% 的 CPU，但您不得抱怨，因为这是保护的一部分。
5. 您理解并同意：本软件的唯一作用是浪费您的时间。

点击“我同意”即表示您已认真阅读并接受以上条款。
"""
        license_text.insert(tk.END, agreement)
        license_text.config(state=tk.DISABLED)

        btn_frame = tk.Frame(page, bg="#F5F7FA")
        btn_frame.pack(pady=15)
        tk.Button(btn_frame, text="我不同意", command=lambda: messagebox.showinfo("不同意也得同意！"), font=("微软雅黑", 10), bg="#F56C6C", fg="white", relief=tk.FLAT, padx=15, pady=5, cursor="hand2").pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="我同意", command=lambda: self.show_page(2), font=("微软雅黑", 10, "bold"), bg=MAIN_COLOR, fg="white", relief=tk.FLAT, padx=15, pady=5, cursor="hand2").pack(side=tk.LEFT, padx=10)

    def create_page_path(self):
        page = tk.Frame(self.container, bg="#F5F7FA")
        self.pages.append(page)
        tk.Label(page, text="选择安装位置", font=("微软雅黑", 16, "bold"), fg=MAIN_COLOR, bg="#F5F7FA").pack(pady=(30, 20))
        path_frame = tk.Frame(page, bg="#F5F7FA")
        path_frame.pack(pady=10, padx=20, fill=tk.X)
        tk.Entry(path_frame, textvariable=self.install_path, font=("微软雅黑", 10), bg="white", fg="#333333", relief=tk.SOLID, bd=1, width=40).pack(side=tk.LEFT, padx=(0, 10))
        tk.Button(path_frame, text="浏览...", command=self.browse_path, font=("微软雅黑", 9), bg="#E4E7ED", fg="#333333", relief=tk.FLAT, padx=10, pady=4, cursor="hand2").pack(side=tk.LEFT)
        tk.Button(page, text="下一步 →", command=lambda: self.show_page(3), font=("微软雅黑", 10, "bold"), bg=MAIN_COLOR, fg="white", relief=tk.FLAT, padx=20, pady=6, cursor="hand2").pack(pady=10)

    def browse_path(self):
        path = filedialog.askdirectory(title="选择安装目录")
        if path:
            self.install_path.set(path)

    def create_page_install(self):
        page = tk.Frame(self.container, bg="#F5F7FA")
        self.pages.append(page)
        tk.Label(page, text="正在安装...", font=("微软雅黑", 16, "bold"), fg=MAIN_COLOR, bg="#F5F7FA").pack(pady=(30, 10))
        self.install_log = tk.Text(page, height=6, font=("Consolas", 9), bg="white", fg="#333333", relief=tk.SOLID, bd=1, wrap=tk.WORD, state=tk.DISABLED)
        self.install_log.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        self.install_progress = ttk.Progressbar(page, length=400, mode='determinate')
        self.install_progress.pack(pady=10)
        self.install_btn = tk.Button(page, text="开始安装", command=self.start_install, font=("微软雅黑", 10, "bold"), bg="#F56C6C", fg="white", relief=tk.FLAT, padx=20, pady=8, cursor="hand2")
        self.install_btn.pack(pady=15)
        self.is_installing = False

    def start_install(self):
        if self.is_installing: return
        self.is_installing = True
        self.install_btn.config(state=tk.DISABLED)
        self.install_log.config(state=tk.NORMAL)
        self.install_log.delete(1.0, tk.END)
        self.install_log.config(state=tk.DISABLED)
        self.install_step = 0
        self.install_messages = [
            "正在复制文件到系统目录...",
            "正在注入代码到注册表...",
            "正在创建桌面快捷方式（共 999 个）...",
            "正在将 CPU 占用率提升至 100%...",
            "安装完成！您的电脑已成功被「保护」！"
        ]
        self.install_progress['value'] = 0
        self._do_install_step()

    def _do_install_step(self):
        if self.install_step >= len(self.install_messages):
            self.show_page(4)
            return
        self.install_log.config(state=tk.NORMAL)
        self.install_log.insert(tk.END, self.install_messages[self.install_step] + "\n")
        self.install_log.see(tk.END)
        self.install_log.config(state=tk.DISABLED)
        self.install_progress['value'] = (self.install_step + 1) * 20
        self.install_step += 1
        delay = random.randint(400, 1000)
        self.root.after(delay, self._do_install_step)

    def create_page_finish(self):
        page = tk.Frame(self.container, bg="#F5F7FA")
        self.pages.append(page)
        tk.Label(page, text="安装完成！", font=("微软雅黑", 20, "bold"), fg=MAIN_COLOR, bg="#F5F7FA").pack(pady=(40, 20))
        tk.Label(page, text="360 不安全卫士 已成功安装在您的电脑上。", font=("微软雅黑", 11), fg="#333333", bg="#F5F7FA", justify=tk.CENTER).pack(pady=10)
        tk.Button(page, text="启动 360 不安全卫士", command=self.launch_main_app, font=("微软雅黑", 12, "bold"), bg=MAIN_COLOR, fg="white", relief=tk.FLAT, padx=30, pady=10, cursor="hand2").pack(pady=30)

    def launch_main_app(self):
        self.root.destroy()
        main_root = tk.Tk()
        app = Unsafe360(main_root)
        main_root.mainloop()


# ==================== 主程序 ====================
class Unsafe360:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("960x640")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_COLOR)

        # 状态变量
        self.is_scanning = False
        self.current_task = None

        self.setup_styles()
        self.create_top_nav()
        self.create_main_layout()
        self.log("欢迎使用 360 不安全卫士...")
        self.log("检测到 9999+ 个变异病毒，请做好心理准备！")

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('default')
        style.configure("Green.Horizontal.TProgressbar", background=MAIN_COLOR, troughcolor="#E4E7ED", thickness=8)

    def create_top_nav(self):
        nav_frame = tk.Frame(self.root, bg=MAIN_COLOR, height=70)
        nav_frame.pack(fill=tk.X)
        nav_frame.pack_propagate(False)

        # 使用Canvas代替emoji Logo
        logo_canvas = tk.Canvas(nav_frame, width=40, height=40, bg=MAIN_COLOR, highlightthickness=0)
        logo_canvas.pack(side=tk.LEFT, padx=(20, 5), pady=15)
        draw_shield(logo_canvas, 20, 20, 30, "white")
        
        tk.Label(nav_frame, text="360安全卫士", font=("微软雅黑", 18, "bold"), fg="white", bg=MAIN_COLOR).pack(side=tk.LEFT, pady=15)

        # 导航菜单
        menus = [("我的电脑", None), ("木马查杀", self.virus_scan), ("电脑清理", self.clean_garbage), 
                 ("系统修复", self.full_check), ("优化加速", self.speed_up)]
        
        for text, cmd in menus:
            lbl = tk.Label(nav_frame, text=text, font=("微软雅黑", 10), fg="white", bg=MAIN_COLOR, cursor="hand2")
            lbl.pack(side=tk.LEFT, padx=15, pady=25)
            if cmd:
                lbl.bind("<Button-1>", lambda e, c=cmd: c())

    def create_main_layout(self):
        main_frame = tk.Frame(self.root, bg=BG_COLOR)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        # 左侧
        left_frame = tk.Frame(main_frame, bg=BG_COLOR)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))

        scan_card = tk.Frame(left_frame, bg="white", highlightbackground="#E4E7ED", highlightthickness=1)
        scan_card.pack(fill=tk.X, pady=(0, 15))

        # 动感雷达 Canvas
        self.radar_canvas = tk.Canvas(scan_card, width=220, height=220, bg="white", highlightthickness=0)
        self.radar_canvas.pack(side=tk.LEFT, padx=30, pady=30)
        self.draw_radar_idle()

        text_frame = tk.Frame(scan_card, bg="white")
        text_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=40)

        self.scan_title = tk.Label(text_frame, text="360安全卫士建议您全面体检", font=("微软雅黑", 16, "bold"), fg="#333333", bg="white")
        self.scan_title.pack(anchor=tk.W, pady=(10, 5))
        self.scan_subtitle = tk.Label(text_frame, text="经常体检可检测电脑隐患，保持电脑「生命危险」", font=("微软雅黑", 9), fg="#888888", bg="white")
        self.scan_subtitle.pack(anchor=tk.W, pady=(0, 20))

        self.scan_btn = tk.Button(text_frame, text="立即体检", font=("微软雅黑", 14, "bold"), bg=MAIN_COLOR, fg="white", 
                                  activebackground="#18A840", activeforeground="white", relief=tk.FLAT, width=15, pady=8, cursor="hand2",
                                  command=self.full_check)
        self.scan_btn.pack(anchor=tk.W)

        self.progress = ttk.Progressbar(left_frame, length=600, mode='determinate', style="Green.Horizontal.TProgressbar")
        self.progress.pack(fill=tk.X, pady=(0, 15))

        # 日志区
        log_frame = tk.Frame(left_frame, bg="white", highlightbackground="#E4E7ED", highlightthickness=1)
        log_frame.pack(fill=tk.BOTH, expand=True)
        tk.Label(log_frame, text="实时运行日志 (安全大脑连接中)", font=("微软雅黑", 9, "bold"), fg="#888888", bg="white").pack(anchor=tk.W, padx=10, pady=5)
        
        self.log_text = tk.Text(log_frame, height=8, font=("Consolas", 10), bg="white", fg="#333333", relief=tk.FLAT, wrap=tk.WORD, state=tk.DISABLED)
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

        # 右侧边栏
        right_frame = tk.Frame(main_frame, bg="white", highlightbackground="#E4E7ED", highlightthickness=1, width=240)
        right_frame.pack(side=tk.RIGHT, fill=tk.Y)
        right_frame.pack_propagate(False)

        tk.Label(right_frame, text="安全防护中心", font=("微软雅黑", 12, "bold"), fg=MAIN_COLOR, bg="white").pack(pady=(20, 10), anchor=tk.W, padx=20)

        # 快捷工具网格
        grid_frame = tk.Frame(right_frame, bg="white")
        grid_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tools = [
            ("trash", "垃圾清理", self.clean_garbage), 
            ("lightning", "一键加速", self.speed_up),
            ("virus", "病毒查杀", self.virus_scan),
            ("shield", "系统修复", self.full_check)
        ]
        
        for i, (icon_type, name, cmd) in enumerate(tools):
            r, c = divmod(i, 2)
            btn_frame = tk.Frame(grid_frame, bg="white", cursor="hand2")
            btn_frame.grid(row=r, column=c, padx=15, pady=10)
            
            # 图标
            icon_canvas = tk.Canvas(btn_frame, width=40, height=40, bg="white", highlightthickness=0)
            icon_canvas.pack()
            if icon_type == "trash": draw_trash(icon_canvas, 20, 20, 30, MAIN_COLOR)
            elif icon_type == "lightning": draw_lightning(icon_canvas, 20, 20, 30, MAIN_COLOR)
            elif icon_type == "virus": draw_virus(icon_canvas, 20, 20, 30, MAIN_COLOR)
            elif icon_type == "shield": draw_shield(icon_canvas, 20, 20, 30, MAIN_COLOR)
            
            lbl = tk.Label(btn_frame, text=name, font=("微软雅黑", 9), bg="white", fg="#333333")
            lbl.pack()
            
            # 绑定点击事件
            for widget in (btn_frame, icon_canvas, lbl):
                widget.bind("<Button-1>", lambda e, c=cmd: c())

        # 退出按钮
        exit_btn = tk.Button(right_frame, text="退出程序", font=("微软雅黑", 10, "bold"), bg="#FFF0F0", fg="#F56C6C", 
                             relief=tk.FLAT, cursor="hand2", pady=8, command=self.exit_app)
        exit_btn.pack(side=tk.BOTTOM, fill=tk.X, padx=20, pady=20)

    def draw_radar_idle(self):
        self.radar_canvas.delete("all")
        self.radar_canvas.create_oval(20, 20, 200, 200, outline="#E8F9EF", width=15, fill="#F4FDF7")
        self.radar_canvas.create_oval(40, 40, 180, 180, outline=MAIN_COLOR, width=3, fill="")
        # 心电图折线
        self.radar_canvas.create_line(60, 110, 80, 110, 90, 70, 110, 160, 120, 110, 160, 110, fill=MAIN_COLOR, width=2)

    def draw_radar_scanning(self, angle):
        """绘制旋转扫描效果"""
        self.radar_canvas.delete("scan")
        cx, cy, r = 110, 110, 80
        rad = math.radians(angle)
        x = cx + r * math.cos(rad)
        y = cy + r * math.sin(rad)
        self.radar_canvas.create_line(cx, cy, x, y, fill=MAIN_COLOR, width=2, tags="scan")

    def log(self, msg):
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, msg + "\n")
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)
        self.root.update()

    # ==================== 核心功能补全 ====================
    
    def run_progress(self, duration, callback, update_ui_callback=None):
        """通用的进度条和UI更新引擎，防止卡死"""
        if self.is_scanning: return
        self.is_scanning = True
        self.progress['value'] = 0
        
        start_time = time.time()
        angle = 0

        def step():
            nonlocal angle
            elapsed = time.time() - start_time
            progress_val = min((elapsed / duration) * 100, 100)
            self.progress['value'] = progress_val

            # 雷达动画
            self.draw_radar_scanning(angle)
            angle = (angle + 15) % 360

            if update_ui_callback:
                update_ui_callback(elapsed)

            if elapsed < duration:
                self.root.after(50, step)
            else:
                self.progress['value'] = 100
                self.is_scanning = False
                self.draw_radar_idle() # 恢复原状
                callback()

        step()

    def full_check(self):
        if self.is_scanning: return
        self.log("开始全面体检...")
        self.scan_title.config(text="正在全面扫描系统...")
        self.scan_subtitle.config(text="请不要关闭窗口，否则后果自负")
        self.scan_btn.config(state=tk.DISABLED, text="体检中...")
        
        problems = [
            "发现木马：您的鼠标指针里有虫子！",
            "发现漏洞：您的智商余额不足，请充值！",
            "发现风险：桌面上有 1 个隐藏文件夹，名字叫 '千万别点'",
            "主页被劫持：浏览器默认打开的是 4399 小游戏！",
            "发现垃圾：内存条里住着一只蟑螂。",
            "极度危险：系统检测到您正在使用一款名为360的病毒。"
        ]
        found = []
        
        def update_ui(elapsed):
            if int(elapsed * 2) < len(problems) and int(elapsed * 2) > len(found) - 1:
                p = random.choice(problems)
                if p not in found:
                    found.append(p)
                    self.log("警告: " + p)

        def done():
            self.scan_title.config(text="体检完成！您的电脑非常危险")
            self.scan_subtitle.config(text="建议立即卸载本软件，但本软件拒绝被卸载")
            self.scan_btn.config(state=tk.NORMAL, text="重新体检")
            self.log("体检完成。发现大量致命隐患。")
            
            # 弹出结果窗口
            self.show_scan_result_dialog(found)

        self.run_progress(3.0, done, update_ui)

    def show_scan_result_dialog(self, problems):
        """自定义体检结果弹窗，比messagebox更有意思"""
        dialog = tk.Toplevel(self.root)
        dialog.title("体检报告")
        dialog.geometry("400x300")
        dialog.configure(bg="white")
        dialog.transient(self.root) # 依附于主窗口
        dialog.grab_set() # 模态窗口
        
        tk.Label(dialog, text="系统体检报告", font=("微软雅黑", 14, "bold"), fg="#F56C6C", bg="white").pack(pady=10)
        
        text = tk.Text(dialog, font=("微软雅黑", 10), bg="white", fg="#333333", relief=tk.FLAT, wrap=tk.WORD)
        text.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        for p in problems:
            text.insert(tk.END, "- " + p + "\n")
        text.insert(tk.END, "\n结论：您的大脑需要格式化！")
        text.config(state=tk.DISABLED)
        
        btn_frame = tk.Frame(dialog, bg="white")
        btn_frame.pack(pady=10)
        
        def fake_fix():
            messagebox.showinfo("修复失败", "系统拒绝治疗，并扇了您一巴掌。", parent=dialog)
            dialog.destroy()
            
        tk.Button(btn_frame, text="一键修复", command=fake_fix, font=("微软雅黑", 10), bg=MAIN_COLOR, fg="white", relief=tk.FLAT, padx=15, pady=5, cursor="hand2").pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="放弃治疗", command=dialog.destroy, font=("微软雅黑", 10), bg="#E4E7ED", fg="#333333", relief=tk.FLAT, padx=15, pady=5, cursor="hand2").pack(side=tk.LEFT, padx=10)

    def virus_scan(self):
        if self.is_scanning: return
        self.log("开始病毒查杀（其实是养蛊）...")
        self.scan_title.config(text="正在查杀木马...")
        self.scan_subtitle.config(text="正在提取病毒样本")
        self.scan_btn.config(state=tk.DISABLED)
        
        viruses = ["Trojan.智商税", "Worm.熬夜猝死", "Ransom.减肥失败", "Adware.脱发", "Spyware.单身狗监视器"]
        found = []
        
        def update_ui(elapsed):
            if int(elapsed * 1.5) > len(found) and len(found) < 3:
                v = random.choice(viruses)
                found.append(v)
                self.log(f"发现新型病毒：{v}，已隔离（骗你的）")

        def done():
            self.scan_title.config(text="360安全卫士建议您全面体检")
            self.scan_subtitle.config(text="经常体检可检测电脑隐患，保持电脑「生命危险」")
            self.scan_btn.config(state=tk.NORMAL)
            self.log("查杀完毕！本软件就是最大的病毒，告辞！")
            
            # 弹出杀毒结果
            if found:
                res = messagebox.askyesno("查杀结果", f"发现 {len(found)} 个病毒，是否立即处理？\n(病毒名: {', '.join(found)})")
                if res:
                    messagebox.showerror("处理失败", "病毒过于强大，已将您的杀毒软件反杀。")
                else:
                    self.log("病毒表示：感谢不杀之恩，我们继续搞破坏。")

        self.run_progress(2.5, done, update_ui)

    def speed_up(self):
        if self.is_scanning: return
        self.log("开始加速（超频中）...")
        self.scan_title.config(text="正在释放内存...")
        self.scan_subtitle.config(text="正在将您的CPU放入微波炉加热")
        self.scan_btn.config(state=tk.DISABLED)
        
        def done():
            self.scan_title.config(text="360安全卫士建议您全面体检")
            self.scan_subtitle.config(text="经常体检可检测电脑隐患，保持电脑「生命危险」")
            self.scan_btn.config(state=tk.NORMAL)
            mem = random.randint(200, 999)
            self.log(f"加速完成！释放了 {mem} MB 假内存。")
            messagebox.showinfo("一键加速", f"成功释放 {mem}MB 内存！\n但你的CPU温度升高了 20 度，风扇正在起飞。")

        self.run_progress(1.5, done)

    def clean_garbage(self):
        if self.is_scanning: return
        self.log("开始清理垃圾...")
        self.scan_title.config(text="正在清理系统垃圾...")
        self.scan_subtitle.config(text="正在删除您的学习资料")
        self.scan_btn.config(state=tk.DISABLED)
        
        def done():
            self.scan_title.config(text="360安全卫士建议您全面体检")
            self.scan_subtitle.config(text="经常体检可检测电脑隐患，保持电脑「生命危险」")
            self.scan_btn.config(state=tk.NORMAL)
            garbage = random.randint(5, 200)
            self.log(f"清理完成！清理了 {garbage} GB 垃圾。")
            messagebox.showinfo("垃圾清理", f"成功清理 {garbage}GB 垃圾！\n顺便把您桌面的作业也一起删除了，惊不惊喜？")

        self.run_progress(2.0, done)

    def exit_app(self):
        if self.is_scanning:
            messagebox.showwarning("无法退出", "安全扫描正在进行，为了您的安全（和我的业绩），禁止退出！")
            return
            
        if messagebox.askyesno("终极警告", "确定退出吗？退出后电脑将自动爆炸（假的）！"):
            self.root.destroy()
        else:
            self.log("聪明！继续留在危险之中吧！")

# ==================== 入口 ====================
if __name__ == "__main__":
    install_root = tk.Tk()
    wizard = InstallWizard(install_root)
    install_root.mainloop()
