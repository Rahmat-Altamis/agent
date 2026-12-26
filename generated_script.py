import os
import queue
import subprocess
import sys
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

import yt_dlp


class DownloadCancelled(Exception):
    pass


class QueueLogger:
    def __init__(self, emit):
        self.emit = emit

    def debug(self, message):
        if message and '[download]' not in str(message):
            self.emit(str(message))

    def warning(self, message):
        self.emit('Warning: ' + str(message))

    def error(self, message):
        self.emit('Error: ' + str(message))


class YouTubeDownloaderApp(tk.Tk):
    FORMATS = {
        'Best MP4 (single file)': 'best[ext=mp4]/best',
        '1080p or lower (single file)': 'best[ext=mp4][height<=1080]/best[height<=1080]/best',
        'Audio only (M4A)': 'bestaudio[ext=m4a]/bestaudio/best',
    }

    def __init__(self):
        super().__init__()
        self.title('YouTube Video Downloader')
        self.geometry('820x620')
        self.minsize(700, 540)

        self.events = queue.Queue()
        self.cancel_event = threading.Event()
        self.worker = None

        self.url_var = tk.StringVar()
        self.folder_var = tk.StringVar(value=str(Path.home() / 'Downloads'))
        self.format_var = tk.StringVar(value=next(iter(self.FORMATS)))
        self.status_var = tk.StringVar(value='Ready')

        self.build_interface()
        self.protocol('WM_DELETE_WINDOW', self.on_close)
        self.after(100, self.poll_events)

    def build_interface(self):
        main = ttk.Frame(self, padding=16)
        main.pack(fill='both', expand=True)
        main.columnconfigure(1, weight=1)
        main.rowconfigure(8, weight=1)

        ttk.Label(main, text='YouTube URL:').grid(
            row=0, column=0, sticky='w', padx=(0, 10), pady=6
        )
        self.url_entry = ttk.Entry(main, textvariable=self.url_var)
        self.url_entry.grid(row=0, column=1, sticky='ew', pady=6)
        self.url_entry.focus_set()

        ttk.Label(main, text='Format:').grid(
            row=1, column=0, sticky='w', padx=(0, 10), pady=6
        )
        self.format_box = ttk.Combobox(
            main,
            textvariable=self.format_var,
            values=list(self.FORMATS.keys()),
            state='readonly',
        )
        self.format_box.grid(row=1, column=1, sticky='ew', pady=6)

        ttk.Label(main, text='Save folder:').grid(
            row=2, column=0, sticky='w', padx=(0, 10), pady=6
        )
        self.folder_entry = ttk.Entry(main, textvariable=self.folder_var)
        self.folder_entry.grid(row=2, column=1, sticky='ew', pady=6)

        folder_buttons = ttk.Frame(main)
        folder_buttons.grid(row=2, column=2, sticky='e', padx=(8, 0))
        ttk.Button(
            folder_buttons, text='Browse', command=self.choose_folder
        ).pack(side='left')
        ttk.Button(
            folder_buttons, text='Open', command=self.open_folder
        ).pack(side='left', padx=(6, 0))

        buttons = ttk.Frame(main)
        buttons.grid(row=3, column=0, columnspan=3, sticky='w', pady=(12, 8))

        self.start_button = ttk.Button(
            buttons, text='Download', command=self.start_download
        )
        self.start_button.pack(side='left')

        self.cancel_button = ttk.Button(
            buttons,
            text='Cancel',
            command=self.cancel_download,
            state='disabled',
        )
        self.cancel_button.pack(side='left', padx=(8, 0))

        self.progress = ttk.Progressbar(
            main, mode='determinate', maximum=100
        )
        self.progress.grid(
            row=4, column=0, columnspan=3, sticky='ew', pady=(4, 6)
        )

        ttk.Label(main, textvariable=self.status_var).grid(
            row=5, column=0, columnspan=3, sticky='w', pady=(0, 10)
        )

        ttk.Label(main, text='Activity log:').grid(
            row=6, column=0, columnspan=3, sticky='w'
        )

        log_frame = ttk.Frame(main)
        log_frame.grid(
            row=8, column=0, columnspan=3, sticky='nsew', pady=(4, 0)
        )
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)

        self.log_text = tk.Text(
            log_frame, height=15, wrap='word', state='disabled'
        )
        self.log_text.grid(row=0, column=0, sticky='nsew')

        scrollbar = ttk.Scrollbar(
            log_frame, orient='vertical', command=self.log_text.yview
        )
        scrollbar.grid(row=0, column=1, sticky='ns')
        self.log_text.configure(yscrollcommand=scrollbar.set)

    def choose_folder(self):
        selected = filedialog.askdirectory(
            initialdir=self.folder_var.get() or str(Path.home())
        )
        if selected:
            self.folder_var.set(selected)

    def open_folder(self):
        folder = Path(self.folder_var.get()).expanduser()
        try:
            folder.mkdir(parents=True, exist_ok=True)
            if sys.platform.startswith('win'):
                os.startfile(str(folder))
            elif sys.platform == 'darwin':
                subprocess.Popen(['open', str(folder)])
            else:
                subprocess.Popen(['xdg-open', str(folder)])
        except Exception as exc:
            messagebox.showerror('Unable to open folder', str(exc), parent=self)

    def log(self, message):
        self.log_text.configure(state='normal')
        self.log_text.insert('end', message.rstrip() + '\n')
        self.log_text.see('end')
        self.log_text.configure(state='disabled')

    def start_download(self):
        if self.worker and self.worker.is_alive():
            return

        url = self.url_var.get().strip()
        if not url:
            messagebox.showwarning(
                'Missing URL', 'Enter a YouTube video URL.', parent=self
            )
            return

        if not url.lower().startswith(('http://', 'https://')):
            messagebox.showwarning(
                'Invalid URL',
                'Enter a complete URL beginning with http:// or https://.',
                parent=self,
            )
            return

        folder = Path(self.folder_var.get()).expanduser()
        try:
            folder.mkdir(parents=True, exist_ok=True)
        except OSError as exc:
            messagebox.showerror(
                'Invalid folder', str(exc), parent=self
            )
            return

        selector = self.FORMATS[self.format_var.get()]
        self.cancel_event.clear()
        self.progress.configure(value=0)
        self.status_var.set('Starting download...')
        self.start_button.configure(state='disabled')
        self.cancel_button.configure(state='normal')
        self.log('Starting: ' + url)

        self.worker = threading.Thread(
            target=self.download_worker,
            args=(url, folder, selector),
            daemon=True,
        )
        self.worker.start()

    def cancel_download(self):
        if self.worker and self.worker.is_alive():
            self.cancel_event.set()
            self.status_var.set('Cancelling...')
            self.cancel_button.configure(state='disabled')

    def download_worker(self, url, folder, selector):
        def progress_hook(data):
            if self.cancel_event.is_set():
                raise DownloadCancelled()

            status = data.get('status')
            if status == 'downloading':
                downloaded = data.get('downloaded_bytes') or 0
                total = (
                    data.get('total_bytes')
                    or data.get('total_bytes_estimate')
                    or 0
                )
                percent = (downloaded / total * 100) if total else 0
                percent = max(0, min(100, percent))

                message = f'Downloading: {percent:.1f}%'
                speed = data.get('speed')
                if speed:
                    message += f' | {speed / 1024 / 1024:.2f} MB/s'

                eta = data.get('eta')
                if eta is not None:
                    message += f' | ETA: {eta}s'

                self.events.put(('progress', percent))
                self.events.put(('status', message))
            elif status == 'finished':
                self.events.put(('progress', 100))
                self.events.put(
                    ('status', 'Download finished. Finalizing file...')
                )

        options = {
            'format': selector,
            'outtmpl': str(folder / '%(title)s [%(id)s].%(ext)s'),
            'noplaylist': True,
            'quiet': True,
            'no_warnings': False,
            'progress_hooks': [progress_hook],
            'logger': QueueLogger(
                lambda message: self.events.put(('log', message))
            ),
            'windowsfilenames': sys.platform.startswith('win'),
        }

        try:
            with yt_dlp.YoutubeDL(options) as downloader:
                downloader.download([url])

            if self.cancel_event.is_set():
                self.events.put(
                    ('done', 'cancelled', 'Download cancelled.')
                )
            else:
                self.events.put(
                    ('done', 'success', 'Download complete.')
                )
        except Exception as exc:
            if self.cancel_event.is_set():
                self.events.put(
                    ('done', 'cancelled', 'Download cancelled.')
                )
            else:
                self.events.put(('done', 'error', str(exc)))

    def poll_events(self):
        try:
            while True:
                event = self.events.get_nowait()
                kind = event[0]

                if kind == 'log':
                    self.log(event[1])
                elif kind == 'status':
                    self.status_var.set(event[1])
                elif kind == 'progress':
                    self.progress.configure(value=event[1])
                elif kind == 'done':
                    self.handle_done(event[1], event[2])
        except queue.Empty:
            pass

        self.after(100, self.poll_events)

    def handle_done(self, kind, message):
        self.start_button.configure(state='normal')
        self.cancel_button.configure(state='disabled')
        self.status_var.set(message)
        self.log(message)

        if kind == 'success':
            messagebox.showinfo(
                'Download complete', message, parent=self
            )
        elif kind == 'error':
            self.progress.configure(value=0)
            messagebox.showerror(
                'Download failed', message, parent=self
            )

    def on_close(self):
        self.cancel_event.set()
        self.destroy()


if __name__ == '__main__':
    app = YouTubeDownloaderApp()
    app.mainloop()
