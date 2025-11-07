import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import mysql.connector
from datetime import datetime
import os

class SemanticCodeSearchEngine:
    def __init__(self, root):
        self.root = root
        self.root.title("Semantic Code Search Engine")
        self.root.geometry("1400x800")
        self.root.configure(bg='#f0f0f0')
        
        # Database connection
        self.conn = None
        self.cursor = None
        self.current_user = None
        
        # Create login screen first
        self.create_login_screen()
        
    def create_login_screen(self):
        """Create login interface"""
        self.login_frame = tk.Frame(self.root, bg='#2c3e50', width=1400, height=800)
        self.login_frame.place(x=0, y=0, relwidth=1, relheight=1)
        
        # Title
        title_label = tk.Label(self.login_frame, text="Semantic Code Search Engine", 
                              font=('Arial', 28, 'bold'), bg='#2c3e50', fg='white')
        title_label.pack(pady=60)
        
        subtitle_label = tk.Label(self.login_frame, text="Search and discover code snippets intelligently", 
                                 font=('Arial', 12), bg='#2c3e50', fg='#ecf0f1')
        subtitle_label.pack(pady=10)
        
        # Login card
        login_card = tk.Frame(self.login_frame, bg='white', padx=40, pady=40)
        login_card.pack(pady=40)
        
        tk.Label(login_card, text="Database Connection", font=('Arial', 16, 'bold'), 
                bg='white', fg='#2c3e50').grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Connection fields
        tk.Label(login_card, text="Host:", font=('Arial', 11), bg='white').grid(row=1, column=0, sticky='w', pady=8)
        self.host_entry = ttk.Entry(login_card, width=30, font=('Arial', 10))
        self.host_entry.insert(0, "localhost")
        self.host_entry.grid(row=1, column=1, pady=8, padx=(10, 0))
        
        tk.Label(login_card, text="User:", font=('Arial', 11), bg='white').grid(row=2, column=0, sticky='w', pady=8)
        self.user_entry = ttk.Entry(login_card, width=30, font=('Arial', 10))
        self.user_entry.insert(0, "root")
        self.user_entry.grid(row=2, column=1, pady=8, padx=(10, 0))
        
        tk.Label(login_card, text="Password:", font=('Arial', 11), bg='white').grid(row=3, column=0, sticky='w', pady=8)
        self.pass_entry = ttk.Entry(login_card, width=30, font=('Arial', 10), show="*")
        self.pass_entry.grid(row=3, column=1, pady=8, padx=(10, 0))
        
        tk.Label(login_card, text="Database:", font=('Arial', 11), bg='white').grid(row=4, column=0, sticky='w', pady=8)
        # Changed default DB to "scse" to match your SQL dump/schema
        self.db_entry = ttk.Entry(login_card, width=30, font=('Arial', 10))
        self.db_entry.insert(0, "scse")
        self.db_entry.grid(row=4, column=1, pady=8, padx=(10, 0))
        
        tk.Label(login_card, text="User ID:", font=('Arial', 11), bg='white').grid(row=5, column=0, sticky='w', pady=8)
        self.login_user_id = ttk.Entry(login_card, width=30, font=('Arial', 10))
        self.login_user_id.insert(0, "user_123")
        self.login_user_id.grid(row=5, column=1, pady=8, padx=(10, 0))
        
        # Login button
        login_btn = tk.Button(login_card, text="Connect & Login", command=self.login,
                             bg='#3498db', fg='white', font=('Arial', 12, 'bold'),
                             padx=20, pady=10, relief='flat', cursor='hand2')
        login_btn.grid(row=6, column=0, columnspan=2, pady=(20, 0))
        
    def login(self):
        """Connect to database and login"""
        try:
            self.conn = mysql.connector.connect(
                host=self.host_entry.get(),
                user=self.user_entry.get(),
                password=self.pass_entry.get(),
                database=self.db_entry.get()
            )
            self.cursor = self.conn.cursor()
            self.current_user = self.login_user_id.get()
            
            # Verify user exists
            self.cursor.execute("SELECT Username FROM user WHERE UserID = %s", (self.current_user,))
            result = self.cursor.fetchone()
            
            if result:
                username = result[0]
                messagebox.showinfo("Success", f"Welcome {username}!")
                self.login_frame.destroy()
                self.create_main_interface()
            else:
                messagebox.showerror("Error", "User ID not found in database!")
                
        except mysql.connector.Error as err:
            messagebox.showerror("Connection Error", f"Error: {err}")
    
    def create_main_interface(self):
        """Create main application interface"""
        # Header
        header = tk.Frame(self.root, bg='#34495e', height=80)
        header.pack(fill='x', side='top')
        
        tk.Label(header, text="🔍 Semantic Code Search", font=('Arial', 20, 'bold'),
                bg='#34495e', fg='white').pack(side='left', padx=20, pady=20)
        
        tk.Label(header, text=f"User: {self.current_user}", font=('Arial', 11),
                bg='#34495e', fg='#ecf0f1').pack(side='right', padx=20)
        
        # Main container
        main_container = tk.Frame(self.root, bg='#ecf0f1')
        main_container.pack(fill='both', expand=True)
        
        # Create tabs
        self.notebook = ttk.Notebook(main_container)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Configure tab style
        style = ttk.Style()
        style.configure('TNotebook.Tab', font=('Arial', 11, 'bold'))
        
        # Add tabs (including upload tab)
        self.create_search_tab()
        self.create_upload_tab()   # <<-- ensure upload tab is created & visible
        self.create_my_projects_tab()
        self.create_browse_snippets_tab()
        self.create_feedback_tab()
        self.create_analytics_tab()
        
    def create_search_tab(self):
        """Create code search tab"""
        search_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(search_frame, text="🔎 Search Code")
        
        # Search section
        search_section = tk.Frame(search_frame, bg='white', pady=30)
        search_section.pack(fill='x', padx=40)
        
        tk.Label(search_section, text="Search for Code Snippets", 
                font=('Arial', 18, 'bold'), bg='white', fg='#2c3e50').pack(pady=(0, 20))
        
        search_input_frame = tk.Frame(search_section, bg='white')
        search_input_frame.pack(fill='x')
        
        self.search_entry = tk.Entry(search_input_frame, font=('Arial', 14), 
                                     relief='solid', borderwidth=1)
        self.search_entry.pack(side='left', fill='x', expand=True, ipady=8)
        self.search_entry.bind('<Return>', lambda e: self.search_code())
        
        search_btn = tk.Button(search_input_frame, text="Search", command=self.search_code,
                              bg='#3498db', fg='white', font=('Arial', 12, 'bold'),
                              padx=30, pady=5, relief='flat', cursor='hand2')
        search_btn.pack(side='left', padx=(10, 0))
        
        # Filters
        filter_frame = tk.Frame(search_section, bg='white')
        filter_frame.pack(fill='x', pady=(15, 0))
        
        tk.Label(filter_frame, text="Language:", font=('Arial', 10), bg='white').pack(side='left', padx=(0, 5))
        self.lang_filter = ttk.Combobox(filter_frame, values=['All', 'Python', 'JavaScript', 'Java', 'C++'], 
                                       state='readonly', width=15, font=('Arial', 10))
        self.lang_filter.set('All')
        self.lang_filter.pack(side='left', padx=(0, 20))
        
        tk.Label(filter_frame, text="Type:", font=('Arial', 10), bg='white').pack(side='left', padx=(0, 5))
        self.type_filter = ttk.Combobox(filter_frame, values=['All', 'Function', 'Class', 'Handler', 'Loop', 'Block'], 
                                       state='readonly', width=15, font=('Arial', 10))
        self.type_filter.set('All')
        self.type_filter.pack(side='left')
        
        # Results section
        results_label = tk.Label(search_frame, text="Search Results", 
                                font=('Arial', 14, 'bold'), bg='white', fg='#2c3e50')
        results_label.pack(pady=(20, 10), padx=40, anchor='w')
        
        # Results treeview
        results_container = tk.Frame(search_frame, bg='white')
        results_container.pack(fill='both', expand=True, padx=40, pady=(0, 20))
        
        columns = ('ID', 'Name', 'Type', 'File', 'Lines', 'Rating')
        self.search_results_tree = ttk.Treeview(results_container, columns=columns, 
                                               show='headings', height=12)
        
        self.search_results_tree.heading('ID', text='ID')
        self.search_results_tree.heading('Name', text='Snippet Name')
        self.search_results_tree.heading('Type', text='Type')
        self.search_results_tree.heading('File', text='File Path')
        self.search_results_tree.heading('Lines', text='Lines')
        self.search_results_tree.heading('Rating', text='Helpfulness')
        
        self.search_results_tree.column('ID', width=60)
        self.search_results_tree.column('Name', width=180)
        self.search_results_tree.column('Type', width=100)
        self.search_results_tree.column('File', width=300)
        self.search_results_tree.column('Lines', width=100)
        self.search_results_tree.column('Rating', width=100)
        
        scrollbar = ttk.Scrollbar(results_container, orient='vertical', 
                                 command=self.search_results_tree.yview)
        self.search_results_tree.configure(yscrollcommand=scrollbar.set)
        
        self.search_results_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Action buttons
        action_frame = tk.Frame(search_frame, bg='white')
        action_frame.pack(fill='x', padx=40, pady=(0, 20))
        
        tk.Button(action_frame, text="View Details", command=self.view_snippet_details,
                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=8, relief='flat', cursor='hand2').pack(side='left', padx=(0, 10))
        
        tk.Button(action_frame, text="Give Feedback", command=self.quick_feedback,
                 bg='#f39c12', fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=8, relief='flat', cursor='hand2').pack(side='left')
        
    def create_upload_tab(self):
        """Create Upload / Edit File tab (file chooser + editor)"""
        upload_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(upload_frame, text="📤 Upload / Edit File")

        top_frame = tk.Frame(upload_frame, bg='white', pady=10)
        top_frame.pack(fill='x', padx=20)

        # Project selection
        tk.Label(top_frame, text="Project:", bg='white').grid(row=0, column=0, sticky='w')
        self.upload_project_cb = ttk.Combobox(top_frame, values=[], state='readonly', width=30)
        self.upload_project_cb.grid(row=0, column=1, padx=8, sticky='w')

        # File Path entry
        tk.Label(top_frame, text="File Path:", bg='white').grid(row=1, column=0, sticky='w', pady=6)
        self.upload_filepath = ttk.Entry(top_frame, width=60)
        self.upload_filepath.grid(row=1, column=1, sticky='w', padx=8, pady=6)

        # Language dropdown
        tk.Label(top_frame, text="Language:", bg='white').grid(row=2, column=0, sticky='w', pady=6)
        self.upload_language = ttk.Combobox(top_frame, values=['Python','JavaScript','Java','C++','Other'], state='readonly', width=20)
        self.upload_language.set('Python')
        self.upload_language.grid(row=2, column=1, sticky='w', padx=8, pady=6)

        # File chooser + load
        btn_frame = tk.Frame(top_frame, bg='white')
        btn_frame.grid(row=0, column=2, rowspan=3, padx=20)

        tk.Button(btn_frame, text="Choose File...", command=self.choose_local_file,
                  bg='#3498db', fg='white', font=('Arial', 10), padx=10).pack(pady=(0,8))
        tk.Button(btn_frame, text="Clear Editor", command=self.clear_upload_editor,
                  bg='#95a5a6', fg='white', font=('Arial', 10), padx=10).pack(pady=(0,8))
        tk.Button(btn_frame, text="Save / Update", command=self.save_uploaded_file,
                  bg='#27ae60', fg='white', font=('Arial', 10), padx=10).pack(pady=(0,8))

        # Editor area
        editor_frame = tk.Frame(upload_frame, bg='white')
        editor_frame.pack(fill='both', expand=True, padx=20, pady=(10,20))

        tk.Label(editor_frame, text="File Content (edit/paste here):", bg='white', anchor='w').pack(anchor='w')
        self.upload_text = scrolledtext.ScrolledText(editor_frame, wrap='none', font=('Consolas', 11), height=25)
        self.upload_text.pack(fill='both', expand=True)

        # Load projects to combobox
        self.load_projects_for_upload()

    def load_projects_for_upload(self):
        """Populate project combobox used when uploading a file"""
        try:
            self.cursor.execute("SELECT ProjectId, projectname FROM project")
            rows = self.cursor.fetchall()
            self._project_map = { str(r[0]): r[1] for r in rows }  # id -> name
            display = [f"{r[0]}: {r[1]}" for r in rows]
            if display:
                self.upload_project_cb['values'] = display
                self.upload_project_cb.current(0)
        except Exception as e:
            messagebox.showerror("Error", f"Could not load projects: {e}")

    def choose_local_file(self):
        """Open file dialog and load file contents into editor; populate FilePath and Language heuristics"""
        file_path = filedialog.askopenfilename(title="Select a code file",
                                               filetypes=[("Code files", "*.py *.js *.java *.cpp *.c *.ts *.txt"), ("All files","*.*")])
        if not file_path:
            return
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to read file: {e}")
            return

        # Populate editor and filepath
        rel_path = os.path.basename(file_path)  # user may edit this to be repo path
        self.upload_text.delete('1.0', tk.END)
        self.upload_text.insert(tk.END, content)
        self.upload_filepath.delete(0, tk.END)
        self.upload_filepath.insert(0, rel_path)

        # Guess language by extension
        ext = os.path.splitext(file_path)[1].lower()
        lang = 'Other'
        if ext == '.py':
            lang = 'Python'
        elif ext in ('.js', '.ts'):
            lang = 'JavaScript'
        elif ext == '.java':
            lang = 'Java'
        elif ext in ('.cpp', '.cc', '.cxx', '.c'):
            lang = 'C++'
        self.upload_language.set(lang)

    def clear_upload_editor(self):
        self.upload_text.delete('1.0', tk.END)
        self.upload_filepath.delete(0, tk.END)
        self.upload_language.set('Python')

    def save_uploaded_file(self):
        """
        Save or update file content into codefile and create/update codesnippet rows.
        Behavior:
        - If a codefile with same FilePath exists in the selected project, update it.
        - Else insert a new codefile with generated FileId (F + timestamp).
        - Remove existing codesnippet rows for that FileId and insert one new snippet that spans the whole file.
        """
        # Validate inputs
        proj_sel = self.upload_project_cb.get()
        if not proj_sel:
            messagebox.showwarning("Warning", "Select a project before saving")
            return
        try:
            project_id = int(proj_sel.split(':',1)[0])
        except:
            messagebox.showwarning("Warning", "Invalid project selected")
            return

        file_path_val = self.upload_filepath.get().strip()
        language = self.upload_language.get().strip()
        content = self.upload_text.get('1.0', tk.END).rstrip('\n')

        if not file_path_val:
            messagebox.showwarning("Warning", "Enter a file path (e.g. src/utils.py)")
            return
        if content.strip() == "":
            confirm = messagebox.askyesno("Confirm", "Content is empty. Do you want to save an empty file?")
            if not confirm:
                return

        # Start DB transaction or safe sequence
        try:
            # 1) check if file exists for this project by FilePath
            self.cursor.execute("SELECT FileId FROM codefile WHERE FilePath = %s AND PrId = %s LIMIT 1", (file_path_val, project_id))
            row = self.cursor.fetchone()
            if row:
                file_id = row[0]
                # Update codefile's LastModComHash (datetime)
                now_dt = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                self.cursor.execute("UPDATE codefile SET Language=%s, LastModComHash=%s WHERE FileId = %s", (language, now_dt, file_id))
            else:
                # Generate new FileId
                file_id = f"F{int(datetime.utcnow().timestamp())}"
                now_dt = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                self.cursor.execute("INSERT INTO codefile (FileId, FilePath, Language, LastModComHash, PrId) VALUES (%s, %s, %s, %s, %s)",
                                    (file_id, file_path_val, language, now_dt, project_id))

            # 2) Delete existing snippets for this file (we'll re-create)
            self.cursor.execute("DELETE FROM codesnippet WHERE FID = %s", (file_id,))

            # 3) Insert a single snippet that covers full file content
            lines = content.splitlines()
            start_line = 1
            end_line = max(1, len(lines))
            # Generate a new SnippetID: max + 1 (safe when not auto-increment)
            self.cursor.execute("SELECT COALESCE(MAX(SnippetID), 0) FROM codesnippet")
            max_id = self.cursor.fetchone()[0] or 0
            new_snippet_id = int(max_id) + 1

            snippet_name = os.path.basename(file_path_val)
            snippet_type = 'file'

            self.cursor.execute("""
                INSERT INTO codesnippet (SnippetID, SnippetName, SnippetType, StartLine, Endline, VectorID, FID)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (new_snippet_id, snippet_name, snippet_type, start_line, end_line, None, file_id))

            # 4) Commit & refresh
            self.conn.commit()
            messagebox.showinfo("Saved", f"File saved (FileId: {file_id}) and snippet created (SnippetID: {new_snippet_id}).")

            # Refresh related UI
            self.load_my_projects()
        except mysql.connector.Error as err:
            self.conn.rollback()
            messagebox.showerror("DB Error", f"Could not save file: {err}")
        except Exception as e:
            self.conn.rollback()
            messagebox.showerror("Error", f"Unexpected error: {e}")
    
    def create_my_projects_tab(self):
        """Create my projects tab"""
        projects_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(projects_frame, text="📁 My Projects")
        
        # Header
        tk.Label(projects_frame, text="My Projects", 
                font=('Arial', 18, 'bold'), bg='white', fg='#2c3e50').pack(pady=20, padx=40, anchor='w')
        
        # Projects list
        projects_container = tk.Frame(projects_frame, bg='white')
        projects_container.pack(fill='both', expand=True, padx=40, pady=(0, 20))
        
        columns = ('ID', 'Name', 'Repository', 'Role', 'LastActivity')
        self.projects_tree = ttk.Treeview(projects_container, columns=columns, 
                                         show='headings', height=15)
        
        self.projects_tree.heading('ID', text='Project ID')
        self.projects_tree.heading('Name', text='Project Name')
        self.projects_tree.heading('Repository', text='Repository URL')
        self.projects_tree.heading('Role', text='My Role')
        self.projects_tree.heading('LastActivity', text='Last Activity')
        
        self.projects_tree.column('ID', width=80)
        self.projects_tree.column('Name', width=200)
        self.projects_tree.column('Repository', width=400)
        self.projects_tree.column('Role', width=120)
        self.projects_tree.column('LastActivity', width=180)
        
        scrollbar = ttk.Scrollbar(projects_container, orient='vertical', 
                                 command=self.projects_tree.yview)
        self.projects_tree.configure(yscrollcommand=scrollbar.set)
        
        self.projects_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Action buttons
        action_frame = tk.Frame(projects_frame, bg='white')
        action_frame.pack(fill='x', padx=40, pady=(0, 20))
        
        tk.Button(action_frame, text="Refresh Projects", command=self.load_my_projects,
                 bg='#3498db', fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=8, relief='flat', cursor='hand2').pack(side='left', padx=(0, 10))
        
        tk.Button(action_frame, text="View Project Files", command=self.view_project_files,
                 bg='#9b59b6', fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=8, relief='flat', cursor='hand2').pack(side='left')
        
        # Load projects on creation
        self.load_my_projects()
    
    def create_browse_snippets_tab(self):
        """Create browse all snippets tab"""
        browse_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(browse_frame, text="📚 Browse Snippets")
        
        tk.Label(browse_frame, text="All Code Snippets", 
                font=('Arial', 18, 'bold'), bg='white', fg='#2c3e50').pack(pady=20, padx=40, anchor='w')
        
        # Snippets list
        snippets_container = tk.Frame(browse_frame, bg='white')
        snippets_container.pack(fill='both', expand=True, padx=40, pady=(0, 20))
        
        columns = ('ID', 'Name', 'Type', 'File', 'Project', 'Lines', 'Rating')
        self.browse_snippets_tree = ttk.Treeview(snippets_container, columns=columns, 
                                                 show='headings', height=15)
        
        self.browse_snippets_tree.heading('ID', text='ID')
        self.browse_snippets_tree.heading('Name', text='Snippet Name')
        self.browse_snippets_tree.heading('Type', text='Type')
        self.browse_snippets_tree.heading('File', text='File')
        self.browse_snippets_tree.heading('Project', text='Project')
        self.browse_snippets_tree.heading('Lines', text='Lines')
        self.browse_snippets_tree.heading('Rating', text='Helpfulness')
        
        self.browse_snippets_tree.column('ID', width=60)
        self.browse_snippets_tree.column('Name', width=180)
        self.browse_snippets_tree.column('Type', width=100)
        self.browse_snippets_tree.column('File', width=200)
        self.browse_snippets_tree.column('Project', width=150)
        self.browse_snippets_tree.column('Lines', width=100)
        self.browse_snippets_tree.column('Rating', width=100)
        
        scrollbar = ttk.Scrollbar(snippets_container, orient='vertical', 
                                 command=self.browse_snippets_tree.yview)
        self.browse_snippets_tree.configure(yscrollcommand=scrollbar.set)
        
        self.browse_snippets_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Action buttons
        action_frame = tk.Frame(browse_frame, bg='white')
        action_frame.pack(fill='x', padx=40, pady=(0, 20))
        
        tk.Button(action_frame, text="Load All Snippets", command=self.load_all_snippets,
                 bg='#3498db', fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=8, relief='flat', cursor='hand2').pack(side='left', padx=(0, 10))
        
        tk.Button(action_frame, text="View Statistics", command=self.view_snippet_statistics,
                 bg='#e74c3c', fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=8, relief='flat', cursor='hand2').pack(side='left')
    
    def create_feedback_tab(self):
        """Create feedback submission tab"""
        feedback_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(feedback_frame, text="💬 Feedback")
        
        tk.Label(feedback_frame, text="Submit Feedback", 
                font=('Arial', 18, 'bold'), bg='white', fg='#2c3e50').pack(pady=20, padx=40, anchor='w')
        
        # Feedback form
        form_frame = tk.Frame(feedback_frame, bg='white')
        form_frame.pack(fill='x', padx=40, pady=20)
        
        tk.Label(form_frame, text="Snippet ID:", font=('Arial', 11), bg='white').grid(row=0, column=0, sticky='w', pady=10)
        self.fb_snippet_id = ttk.Entry(form_frame, width=30, font=('Arial', 10))
        self.fb_snippet_id.grid(row=0, column=1, pady=10, padx=(10, 0), sticky='w')
        
        tk.Label(form_frame, text="Search Query:", font=('Arial', 11), bg='white').grid(row=1, column=0, sticky='w', pady=10)
        self.fb_query = ttk.Entry(form_frame, width=50, font=('Arial', 10))
        self.fb_query.grid(row=1, column=1, pady=10, padx=(10, 0), sticky='w')
        
        tk.Label(form_frame, text="Was it helpful?", font=('Arial', 11), bg='white').grid(row=2, column=0, sticky='w', pady=10)
        self.fb_helpful = ttk.Combobox(form_frame, values=['Yes', 'No'], state='readonly', width=15, font=('Arial', 10))
        self.fb_helpful.set('Yes')
        self.fb_helpful.grid(row=2, column=1, pady=10, padx=(10, 0), sticky='w')
        
        tk.Label(form_frame, text="Comment:", font=('Arial', 11), bg='white').grid(row=3, column=0, sticky='nw', pady=10)
        self.fb_comment = scrolledtext.ScrolledText(form_frame, width=50, height=5, font=('Arial', 10))
        self.fb_comment.grid(row=3, column=1, pady=10, padx=(10, 0), sticky='w')
        
        tk.Button(form_frame, text="Submit Feedback", command=self.submit_feedback,
                 bg='#27ae60', fg='white', font=('Arial', 11, 'bold'),
                 padx=20, pady=10, relief='flat', cursor='hand2').grid(row=4, column=0, columnspan=2, pady=20)
        
        # Recent feedback
        tk.Label(feedback_frame, text="Recent Feedback", 
                font=('Arial', 14, 'bold'), bg='white', fg='#2c3e50').pack(pady=(20, 10), padx=40, anchor='w')
        
        feedback_container = tk.Frame(feedback_frame, bg='white')
        feedback_container.pack(fill='both', expand=True, padx=40, pady=(0, 20))
        
        columns = ('ID', 'Query', 'Helpful', 'Comment', 'Date')
        self.feedback_tree = ttk.Treeview(feedback_container, columns=columns, 
                                         show='headings', height=8)
        
        self.feedback_tree.heading('ID', text='Snippet ID')
        self.feedback_tree.heading('Query', text='Search Query')
        self.feedback_tree.heading('Helpful', text='Helpful')
        self.feedback_tree.heading('Comment', text='Comment')
        self.feedback_tree.heading('Date', text='Date')
        
        self.feedback_tree.column('ID', width=80)
        self.feedback_tree.column('Query', width=250)
        self.feedback_tree.column('Helpful', width=80)
        self.feedback_tree.column('Comment', width=300)
        self.feedback_tree.column('Date', width=150)
        
        scrollbar = ttk.Scrollbar(feedback_container, orient='vertical', 
                                 command=self.feedback_tree.yview)
        self.feedback_tree.configure(yscrollcommand=scrollbar.set)
        
        self.feedback_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        tk.Button(feedback_frame, text="Refresh Feedback", command=self.load_my_feedback,
                 bg='#3498db', fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=8, relief='flat', cursor='hand2').pack(pady=(10, 20))
        
        self.load_my_feedback()
    
    def create_analytics_tab(self):
        """Create analytics dashboard"""
        analytics_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(analytics_frame, text="📊 Analytics")
        
        tk.Label(analytics_frame, text="Code Search Analytics", 
                font=('Arial', 18, 'bold'), bg='white', fg='#2c3e50').pack(pady=20, padx=40, anchor='w')
        
        # Stats cards
        stats_container = tk.Frame(analytics_frame, bg='white')
        stats_container.pack(fill='x', padx=40, pady=20)
        
        # Create stat cards
        self.create_stat_card(stats_container, "Total Snippets", "0", '#3498db', 0)
        self.create_stat_card(stats_container, "Total Projects", "0", '#27ae60', 1)
        self.create_stat_card(stats_container, "My Feedback", "0", '#f39c12', 2)
        self.create_stat_card(stats_container, "Avg Helpfulness", "0%", '#e74c3c', 3)
        
        # Top snippets
        tk.Label(analytics_frame, text="Top Rated Snippets", 
                font=('Arial', 14, 'bold'), bg='white', fg='#2c3e50').pack(pady=(20, 10), padx=40, anchor='w')
        
        top_container = tk.Frame(analytics_frame, bg='white')
        top_container.pack(fill='both', expand=True, padx=40, pady=(0, 20))
        
        columns = ('Rank', 'ID', 'Name', 'Type', 'Rating', 'Feedback Count')
        self.top_snippets_tree = ttk.Treeview(top_container, columns=columns, 
                                             show='headings', height=10)
        
        self.top_snippets_tree.heading('Rank', text='Rank')
        self.top_snippets_tree.heading('ID', text='ID')
        self.top_snippets_tree.heading('Name', text='Snippet Name')
        self.top_snippets_tree.heading('Type', text='Type')
        self.top_snippets_tree.heading('Rating', text='Helpfulness')
        self.top_snippets_tree.heading('Feedback Count', text='Total Feedback')
        
        self.top_snippets_tree.column('Rank', width=60)
        self.top_snippets_tree.column('ID', width=60)
        self.top_snippets_tree.column('Name', width=200)
        self.top_snippets_tree.column('Type', width=100)
        self.top_snippets_tree.column('Rating', width=120)
        self.top_snippets_tree.column('Feedback Count', width=120)
        
        scrollbar = ttk.Scrollbar(top_container, orient='vertical', 
                                 command=self.top_snippets_tree.yview)
        self.top_snippets_tree.configure(yscrollcommand=scrollbar.set)
        
        self.top_snippets_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        tk.Button(analytics_frame, text="Refresh Analytics", command=self.load_analytics,
                 bg='#3498db', fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=8, relief='flat', cursor='hand2').pack(pady=(10, 20))
        
        self.load_analytics()
    
    def create_stat_card(self, parent, title, value, color, col):
        """Create a statistics card"""
        card = tk.Frame(parent, bg=color, relief='raised', borderwidth=2)
        card.grid(row=0, column=col, padx=10, pady=10, sticky='ew')
        parent.columnconfigure(col, weight=1)
        
        tk.Label(card, text=title, font=('Arial', 11), bg=color, fg='white').pack(pady=(15, 5))
        label = tk.Label(card, text=value, font=('Arial', 24, 'bold'), bg=color, fg='white')
        label.pack(pady=(5, 15))
        
        # Store reference to update later
        if title == "Total Snippets":
            self.total_snippets_label = label
        elif title == "Total Projects":
            self.total_projects_label = label
        elif title == "My Feedback":
            self.my_feedback_label = label
        elif title == "Avg Helpfulness":
            self.avg_helpfulness_label = label
    
    # Search functionality
    def search_code(self):
        """Search for code snippets"""
        query = self.search_entry.get().strip()
        if not query:
            messagebox.showwarning("Warning", "Please enter a search query")
            return
        
        try:
            sql = """
                SELECT cs.SnippetID, cs.SnippetName, cs.SnippetType, 
                       cf.FilePath, CONCAT(cs.StartLine, '-', cs.Endline),
                       CONCAT(ROUND(cs.AvgHelpfulness * 100, 1), '%')
                FROM codesnippet cs
                JOIN codefile cf ON cs.FID = cf.FileId
                WHERE cs.SnippetName LIKE %s OR cs.SnippetType LIKE %s
            """
            
            # Add language filter
            if self.lang_filter.get() != 'All':
                sql += " AND cf.Language = %s"
                params = (f'%{query}%', f'%{query}%', self.lang_filter.get())
            else:
                params = (f'%{query}%', f'%{query}%')
            
            # Add type filter
            if self.type_filter.get() != 'All':
                sql += " AND cs.SnippetType = %s"
                params = params + (self.type_filter.get(),)
            
            sql += " ORDER BY cs.AvgHelpfulness DESC"
            
            self.cursor.execute(sql, params)
            results = self.cursor.fetchall()
            
            self.search_results_tree.delete(*self.search_results_tree.get_children())
            for row in results:
                self.search_results_tree.insert('', 'end', values=row)
            
            if not results:
                messagebox.showinfo("No Results", "No code snippets found matching your search")
                
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Search error: {err}")
    
    def view_snippet_details(self):
        """View details of selected snippet"""
        selection = self.search_results_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a snippet to view")
            return
        
        item = self.search_results_tree.item(selection[0])
        snippet_id = item['values'][0]
        
        try:
            # Get snippet details
            self.cursor.execute("""
                SELECT cs.SnippetID, cs.SnippetName, cs.SnippetType, cs.StartLine, cs.Endline,
                       cs.VectorID, cf.FilePath, cf.Language, p.projectname,
                       cs.AvgHelpfulness
                FROM codesnippet cs
                JOIN codefile cf ON cs.FID = cf.FileId
                JOIN project p ON cf.PrId = p.ProjectId
                WHERE cs.SnippetID = %s
            """, (snippet_id,))
            
            details = self.cursor.fetchone()
            
            if details:
                # Get feedback stats using the function, guard against None
                try:
                    self.cursor.execute("SELECT GetSnippetFeedbackStats(%s)", (snippet_id,))
                    stats_row = self.cursor.fetchone()
                    stats = stats_row[0] if stats_row and stats_row[0] is not None else "No feedback yet."
                except Exception:
                    stats = "No feedback yet."
                
                # Create details window
                details_window = tk.Toplevel(self.root)
                details_window.title(f"Snippet Details - {details[1]}")
                details_window.geometry("600x500")
                details_window.configure(bg='white')
                
                # Header
                header = tk.Frame(details_window, bg='#3498db')
                header.pack(fill='x')
                tk.Label(header, text=f"📄 {details[1]}", font=('Arial', 16, 'bold'),
                        bg='#3498db', fg='white').pack(pady=15)
                
                # Details frame
                details_frame = tk.Frame(details_window, bg='white', padx=30, pady=20)
                details_frame.pack(fill='both', expand=True)
                
                # Safely handle AvgHelpfulness possibly being None
                avg_help = details[9] if details[9] is not None else 0.0
                
                info = [
                    ("Snippet ID:", details[0]),
                    ("Type:", details[2]),
                    ("Lines:", f"{details[3]} - {details[4]}"),
                    ("Language:", details[7]),
                    ("File Path:", details[6]),
                    ("Project:", details[8]),
                    ("Vector ID:", details[5]),
                    ("Helpfulness Rating:", f"{avg_help*100:.1f}%"),
                    ("", ""),
                    ("Feedback Statistics:", stats)
                ]
                
                for i, (label, value) in enumerate(info):
                    if label:
                        tk.Label(details_frame, text=label, font=('Arial', 11, 'bold'),
                                bg='white', anchor='w').grid(row=i, column=0, sticky='w', pady=5)
                        tk.Label(details_frame, text=str(value), font=('Arial', 11),
                                bg='white', anchor='w', wraplength=350).grid(row=i, column=1, sticky='w', pady=5, padx=(10, 0))
                
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error fetching details: {err}")
    
    def quick_feedback(self):
        """Quick feedback for selected snippet"""
        selection = self.search_results_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a snippet to give feedback")
            return
        
        item = self.search_results_tree.item(selection[0])
        snippet_id = item['values'][0]
        
        # Switch to feedback tab and populate snippet ID
        # find index of feedback tab (Notebook order)
        for i in range(self.notebook.index("end")):
            if self.notebook.tab(i, "text").startswith("💬"):
                self.notebook.select(i)
                break
        
        self.fb_snippet_id.delete(0, tk.END)
        self.fb_snippet_id.insert(0, snippet_id)
    
    def load_my_projects(self):
        """Load projects for current user"""
        try:
            sql = """
                SELECT p.ProjectId, p.projectname, p.RepositoryURL, 
                       pc.Role, p.LastCodeActivityAt
                FROM project p
                LEFT JOIN projectcontributer pc ON p.ProjectId = pc.PrID AND pc.UID = %s
            """
            self.cursor.execute(sql, (self.current_user,))
            projects = self.cursor.fetchall()
            
            self.projects_tree.delete(*self.projects_tree.get_children())
            for row in projects:
                role = row[3] if row[3] else "Viewer"
                display_row = (row[0], row[1], row[2], role, row[4])
                self.projects_tree.insert('', 'end', values=display_row)
                
            # Also refresh project combobox in upload tab if present
            try:
                self.load_projects_for_upload()
            except:
                pass
                
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error loading projects: {err}")
    
    def view_project_files(self):
        """View files in selected project"""
        selection = self.projects_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a project")
            return
        
        item = self.projects_tree.item(selection[0])
        project_id = item['values'][0]
        project_name = item['values'][1]
        
        try:
            self.cursor.execute("""
                SELECT FileId, FilePath, Language, LastModComHash
                FROM codefile
                WHERE PrId = %s
            """, (project_id,))
            
            files = self.cursor.fetchall()
            
            # Create files window
            files_window = tk.Toplevel(self.root)
            files_window.title(f"Files in {project_name}")
            files_window.geometry("800x500")
            files_window.configure(bg='white')
            
            tk.Label(files_window, text=f"Files in {project_name}", 
                    font=('Arial', 16, 'bold'), bg='white').pack(pady=20)
            
            # Files treeview
            tree_frame = tk.Frame(files_window, bg='white')
            tree_frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))
            
            columns = ('FileID', 'Path', 'Language', 'LastModified')
            files_tree = ttk.Treeview(tree_frame, columns=columns, show='headings')
            
            files_tree.heading('FileID', text='File ID')
            files_tree.heading('Path', text='File Path')
            files_tree.heading('Language', text='Language')
            files_tree.heading('LastModified', text='Last Modified')
            
            scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=files_tree.yview)
            files_tree.configure(yscrollcommand=scrollbar.set)
            
            files_tree.pack(side='left', fill='both', expand=True)
            scrollbar.pack(side='right', fill='y')
            
            for file in files:
                files_tree.insert('', 'end', values=file)
            
            if not files:
                tk.Label(tree_frame, text="No files found in this project",
                        font=('Arial', 12), bg='white').pack(pady=50)
                
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error loading files: {err}")
    
    def load_all_snippets(self):
        """Load all code snippets"""
        try:
            sql = """
                SELECT cs.SnippetID, cs.SnippetName, cs.SnippetType,
                       cf.FilePath, p.projectname,
                       CONCAT(cs.StartLine, '-', cs.Endline),
                       CONCAT(ROUND(cs.AvgHelpfulness * 100, 1), '%')
                FROM codesnippet cs
                JOIN codefile cf ON cs.FID = cf.FileId
                JOIN project p ON cf.PrId = p.ProjectId
                ORDER BY cs.AvgHelpfulness DESC
            """
            self.cursor.execute(sql)
            snippets = self.cursor.fetchall()
            
            self.browse_snippets_tree.delete(*self.browse_snippets_tree.get_children())
            for row in snippets:
                self.browse_snippets_tree.insert('', 'end', values=row)
                
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error loading snippets: {err}")
    
    def view_snippet_statistics(self):
        """View statistics for selected snippet"""
        selection = self.browse_snippets_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a snippet")
            return
        
        item = self.browse_snippets_tree.item(selection[0])
        snippet_id = item['values'][0]
        
        try:
            self.cursor.execute("SELECT GetSnippetFeedbackStats(%s)", (snippet_id,))
            stats_row = self.cursor.fetchone()
            stats = stats_row[0] if stats_row and stats_row[0] is not None else "No feedback yet."
            messagebox.showinfo("Snippet Statistics", stats)
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error getting statistics: {err}")
    
    def submit_feedback(self):
        """Submit user feedback"""
        snippet_id = self.fb_snippet_id.get().strip()
        query = self.fb_query.get().strip()
        helpful = 'Y' if self.fb_helpful.get() == 'Yes' else 'N'
        comment = self.fb_comment.get('1.0', tk.END).strip()
        
        if not snippet_id or not query:
            messagebox.showwarning("Warning", "Please fill in Snippet ID and Search Query")
            return
        
        try:
            sql = """
                INSERT INTO feedback (SearchQuery, IsHelpfull, Comment, CreatedAt, UID, SID)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            self.cursor.execute(sql, (query, helpful, comment, datetime.now(), 
                                     self.current_user, int(snippet_id)))
            self.conn.commit()
            
            messagebox.showinfo("Success", "Feedback submitted successfully!")
            
            # Clear form
            self.fb_snippet_id.delete(0, tk.END)
            self.fb_query.delete(0, tk.END)
            self.fb_helpful.set('Yes')
            self.fb_comment.delete('1.0', tk.END)
            
            # Refresh feedback list
            self.load_my_feedback()
            
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error submitting feedback: {err}")
    
    def load_my_feedback(self):
        """Load feedback submitted by current user"""
        try:
            sql = """
                SELECT f.SID, f.SearchQuery, f.IsHelpfull, f.Comment, f.CreatedAt
                FROM feedback f
                WHERE f.UID = %s
                ORDER BY f.CreatedAt DESC
                LIMIT 20
            """
            self.cursor.execute(sql, (self.current_user,))
            feedback = self.cursor.fetchall()
            
            self.feedback_tree.delete(*self.feedback_tree.get_children())
            for row in feedback:
                helpful = "Yes" if row[2] in ['Y', 'y', '1', 'T', 't'] else "No"
                display_row = (row[0], row[1], helpful, row[3], row[4])
                self.feedback_tree.insert('', 'end', values=display_row)
                
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error loading feedback: {err}")
    
    def load_analytics(self):
        """Load analytics data"""
        try:
            # Total snippets
            self.cursor.execute("SELECT COUNT(*) FROM codesnippet")
            total_snippets = self.cursor.fetchone()[0]
            self.total_snippets_label.config(text=str(total_snippets))
            
            # Total projects
            self.cursor.execute("SELECT COUNT(*) FROM project")
            total_projects = self.cursor.fetchone()[0]
            self.total_projects_label.config(text=str(total_projects))
            
            # My feedback count
            self.cursor.execute("SELECT COUNT(*) FROM feedback WHERE UID = %s", (self.current_user,))
            my_feedback = self.cursor.fetchone()[0]
            self.my_feedback_label.config(text=str(my_feedback))
            
            # Average helpfulness
            self.cursor.execute("SELECT AVG(AvgHelpfulness) FROM codesnippet")
            avg_help = self.cursor.fetchone()[0]
            avg_help_pct = f"{(avg_help or 0)*100:.1f}%"
            self.avg_helpfulness_label.config(text=avg_help_pct)
            
            # Top rated snippets
            sql = """
                SELECT cs.SnippetID, cs.SnippetName, cs.SnippetType,
                       CONCAT(ROUND(cs.AvgHelpfulness * 100, 1), '%'),
                       COUNT(f.FeedbackID)
                FROM codesnippet cs
                LEFT JOIN feedback f ON cs.SnippetID = f.SID
                GROUP BY cs.SnippetID, cs.SnippetName, cs.SnippetType, cs.AvgHelpfulness
                ORDER BY cs.AvgHelpfulness DESC, COUNT(f.FeedbackID) DESC
                LIMIT 10
            """
            self.cursor.execute(sql)
            top_snippets = self.cursor.fetchall()
            
            self.top_snippets_tree.delete(*self.top_snippets_tree.get_children())
            for i, row in enumerate(top_snippets, 1):
                display_row = (i,) + row
                self.top_snippets_tree.insert('', 'end', values=display_row)
                
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error loading analytics: {err}")

def main():
    root = tk.Tk()
    app = SemanticCodeSearchEngine(root)
    root.mainloop()

if __name__ == "__main__":
    main()