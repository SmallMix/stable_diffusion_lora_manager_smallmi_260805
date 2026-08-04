import sys, os, shutil
from pathlib import Path
from datetime import datetime
from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap

SUPPORTED_EXTS=[".safetensors",".png",".json",".html",".preview"]

class NumericTableWidgetItem(QTableWidgetItem):
    def __lt__(self, other):
        try:
            return float(self.data(Qt.ItemDataRole.UserRole)) < float(other.data(Qt.ItemDataRole.UserRole))
        except Exception:
            return super().__lt__(other)

class DateTableWidgetItem(QTableWidgetItem):
    def __lt__(self, other):
        try:
            return float(self.data(Qt.ItemDataRole.UserRole)) < float(other.data(Qt.ItemDataRole.UserRole))
        except Exception:
            return super().__lt__(other)

def parse_lora_file(file):
    if file.name.lower().endswith('.preview.png'):
        return file.name[:-12], '.preview'
    return file.stem, file.suffix.lower()

class LoRAManager(QWidget):
    def __init__(self):
        super().__init__()
        self.resize(1500,900)
        self.setWindowTitle('Stable Diffusion LoRA Manager')
        self.source_folder=None
        self.target_folder=None
        self.loras={}
        self.original_pixmap=None
        self.build_ui()

    def build_ui(self):
        layout=QVBoxLayout(self)

        top=QHBoxLayout()
        self.source_label=QLabel('尚未選擇來源資料夾 (No Source Folder)')
        btn=QPushButton('選擇LoRA資料夾 (Select LoRA Folder)')
        btn.clicked.connect(self.select_source_folder)
        top.addWidget(self.source_label)
        top.addWidget(btn)
        layout.addLayout(top)

        s=QHBoxLayout()
        s.addWidget(QLabel('搜尋 (Search)：'))
        self.search_edit=QLineEdit()
        self.search_edit.textChanged.connect(self.filter_table)
        s.addWidget(self.search_edit)
        layout.addLayout(s)

        self.stats_label=QLabel('LoRA數量 (Total): 0 | 已選取 (Selected): 0')
        self.stats_label.setFixedHeight(24)
        layout.addWidget(self.stats_label)

        splitter=QSplitter(Qt.Orientation.Horizontal)

        self.table=QTableWidget()
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setColumnCount(9)
        self.table.setHorizontalHeaderLabels(['選取','名稱','修改日期','大小(MB)','LoRA','PNG','JSON','HTML','PREVIEW'])
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSortingEnabled(True)
        self.table.cellClicked.connect(self.preview_selected)
        self.table.currentCellChanged.connect(self.current_row_changed)
        self.table.itemChanged.connect(self.update_selected_count)
        header=self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Interactive)
        for i,w in enumerate([60,400,160,100,70,70,70,70,90]):
            self.table.setColumnWidth(i,w)
        splitter.addWidget(self.table)

        right=QWidget()
        rv=QVBoxLayout(right)
        rv.addWidget(QLabel('預覽圖 (Preview)'))

        self.preview_label=QLabel()
        self.preview_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.preview_label.setStyleSheet('background:white;border:1px solid #ccc;')

        self.scroll_area=QScrollArea()
        self.scroll_area.setWidget(self.preview_label)
        self.scroll_area.setWidgetResizable(True)
        rv.addWidget(self.scroll_area,stretch=1)

        splitter.addWidget(right)
        splitter.setStretchFactor(0,3)
        splitter.setStretchFactor(1,1)
        layout.addWidget(splitter)

        hb=QHBoxLayout()
        for text,func in [('全選 (Select All)',self.select_all),('取消全選 (Unselect All)',self.unselect_all)]:
            b=QPushButton(text)
            b.clicked.connect(func)
            hb.addWidget(b)
        b=QPushButton('開啟所在資料夾 (Open Folder)')
        b.clicked.connect(self.open_selected_folder)
        hb.addWidget(b)
        layout.addLayout(hb)

        tb=QHBoxLayout()
        self.target_label=QLabel('尚未選擇目標資料夾 (No Target Folder)')
        b=QPushButton('選擇目標資料夾 (Select Target Folder)')
        b.clicked.connect(self.select_target_folder)
        tb.addWidget(self.target_label)
        tb.addWidget(b)
        layout.addLayout(tb)

        b=QPushButton('移動選取項目 (Move Selected)')
        b.clicked.connect(self.move_selected)
        layout.addWidget(b)

    def current_row_changed(self,currentRow,currentColumn,previousRow,previousColumn):
        if currentRow>=0:
            self.preview_selected(currentRow,currentColumn)

    def select_source_folder(self):
        f=QFileDialog.getExistingDirectory(self,'選擇LoRA資料夾')
        if f:
            self.source_folder=Path(f)
            self.source_label.setText(f)
            self.scan_folder()

    def scan_folder(self):
        self.loras={}
        for file in self.source_folder.iterdir():
            if not file.is_file():
                continue
            stem,ext=parse_lora_file(file)
            if ext in SUPPORTED_EXTS:
                self.loras.setdefault(stem,{})[ext]=file
        self.populate_table(); self.update_selected_count()

    def populate_table(self):
        self.table.setSortingEnabled(False)
        self.table.setRowCount(0)
        for row,(name,files) in enumerate(sorted(self.loras.items())):
            self.table.insertRow(row)
            chk=QTableWidgetItem(); chk.setCheckState(Qt.CheckState.Unchecked)
            self.table.setItem(row,0,chk)
            self.table.setItem(row,1,QTableWidgetItem(name))
            latest=max(f.stat().st_mtime for f in files.values())
            d=DateTableWidgetItem(datetime.fromtimestamp(latest).strftime('%Y-%m-%d %H:%M'))
            d.setData(Qt.ItemDataRole.UserRole,latest)
            self.table.setItem(row,2,d)
            size=sum(f.stat().st_size for f in files.values())/1024/1024
            si=NumericTableWidgetItem(f'{size:.2f}')
            si.setData(Qt.ItemDataRole.UserRole,size)
            self.table.setItem(row,3,si)
            for c,e in enumerate(['.safetensors','.png','.json','.html','.preview'],start=4):
                self.table.setItem(row,c,QTableWidgetItem('✅' if e in files else '❌'))
        self.table.setSortingEnabled(True)

    def filter_table(self):
        k=self.search_edit.text().lower()
        for r in range(self.table.rowCount()):
            self.table.setRowHidden(r,k not in self.table.item(r,1).text().lower())

    def preview_selected(self,row,col):
        name=self.table.item(row,1).text()
        files=self.loras[name]
        img=files.get('.preview') or files.get('.png')
        if not img:
            self.original_pixmap=None
            self.preview_label.clear()
            self.preview_label.setText('無預覽圖 (No Preview)')
            return
        self.original_pixmap=QPixmap(str(img))
        self.refresh_preview()

    def refresh_preview(self):
        if not self.original_pixmap: return
        self.preview_label.setPixmap(self.original_pixmap.scaled(self.scroll_area.viewport().size(),Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation))

    def resizeEvent(self,event):
        super().resizeEvent(event)
        self.refresh_preview()

    def update_selected_count(self,*args):
        s=sum(1 for r in range(self.table.rowCount()) if self.table.item(r,0) and self.table.item(r,0).checkState()==Qt.CheckState.Checked)
        self.stats_label.setText(f'LoRA數量 (Total): {len(self.loras)} | 已選取 (Selected): {s}')

    def select_all(self):
        for r in range(self.table.rowCount()): self.table.item(r,0).setCheckState(Qt.CheckState.Checked)

    def unselect_all(self):
        for r in range(self.table.rowCount()): self.table.item(r,0).setCheckState(Qt.CheckState.Unchecked)

    def select_target_folder(self):
        f=QFileDialog.getExistingDirectory(self,'選擇目標資料夾')
        if f:
            self.target_folder=Path(f)
            self.target_label.setText(f)

    def open_selected_folder(self):
        r=self.table.currentRow()
        if r<0:return
        name=self.table.item(r,1).text()
        os.startfile(str(next(iter(self.loras[name].values())).parent))

    def move_selected(self):
        if not self.target_folder:
            QMessageBox.warning(self,'警告 (Warning)','請先選擇目標資料夾 (Select Target Folder First)')
            return
        moved=0
        for r in range(self.table.rowCount()):
            it=self.table.item(r,0)
            if not it or it.checkState()!=Qt.CheckState.Checked:
                continue
            name=self.table.item(r,1).text()
            for f in self.loras[name].values():
                dst=self.target_folder/f.name
                if not dst.exists():
                    shutil.move(str(f),str(dst))
            moved+=1
        QMessageBox.information(self,'完成 (Completed)',f'已移動 {moved} 個 LoRA')
        self.scan_folder()

if __name__=='__main__':
    app=QApplication(sys.argv)
    w=LoRAManager()
    w.show()
    sys.exit(app.exec())
