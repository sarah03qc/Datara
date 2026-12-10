using System;
using System.IO;
using System.IO.Compression;
using System.Reflection;
using System.Diagnostics;
using System.Linq;
using System.Text;
using System.Drawing;
using System.Windows.Forms;
using Microsoft.Win32;
using System.Collections.Generic;
using System.Security.Cryptography;
[assembly: AssemblyTitle("Datara 1.0.3")]
[assembly: AssemblyProduct("Datara")]
[assembly: AssemblyVersion("1.0.3.0")]
[assembly: AssemblyFileVersion("1.0.3.0")]

static class Instalador {
    const string Key = @"Software\Microsoft\Windows\CurrentVersion\Uninstall\Datara-1.0.3";
    static string Desktop = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.DesktopDirectory), "Datara.lnk");
    static string StartMenu = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.Programs), "Datara.lnk");
    static string Self { get { return Assembly.GetExecutingAssembly().Location; } }
    static Stream Resource(string key) { return Assembly.GetExecutingAssembly().GetManifestResourceStream(key); }
    static void Alert(string msg) { MessageBox.Show(msg,"Datara 1.0.3",MessageBoxButtons.OK,MessageBoxIcon.Error); }
    static string SafePath(string root,string relative) {
        string path=Path.GetFullPath(Path.Combine(root,relative.Replace('/',Path.DirectorySeparatorChar)));
        if(!path.StartsWith(root.TrimEnd(Path.DirectorySeparatorChar)+Path.DirectorySeparatorChar,StringComparison.OrdinalIgnoreCase)) throw new IOException("Ruta de archivo inv\u00e1lida.");
        for(string p=path;!String.Equals(p,root,StringComparison.OrdinalIgnoreCase);p=Path.GetDirectoryName(p))
            if((File.Exists(p)||Directory.Exists(p)) && (File.GetAttributes(p)&FileAttributes.ReparsePoint)!=0) throw new IOException("No se admiten v\u00ednculos de archivos en la instalaci\u00f3n.");
        return path;
    }
    static string[] Files() { using(var r=new StreamReader(Resource("files"))) return r.ReadToEnd().Split(new[]{'\r','\n'},StringSplitOptions.RemoveEmptyEntries); }
    static string App(string root) {return Path.Combine(root,"Datara.exe");}
    static void Shortcut(string link,string target) {
        var shell=Activator.CreateInstance(Type.GetTypeFromProgID("WScript.Shell"));
        dynamic obj=shell; dynamic sc=obj.CreateShortcut(link);
        sc.TargetPath=target; sc.WorkingDirectory=Path.GetDirectoryName(target); sc.IconLocation=target+",0"; sc.Description="Datara 1.0.3"; sc.Save();
    }
    static void RemoveShortcut(string link,string target) {
        if(!File.Exists(link))return;
        dynamic shell=Activator.CreateInstance(Type.GetTypeFromProgID("WScript.Shell"));
        dynamic sc=shell.CreateShortcut(link);
        if(String.Equals((string)sc.TargetPath,target,StringComparison.OrdinalIgnoreCase)) File.Delete(link);
    }
    static void Register(string root,bool desktop) {
        using(var k=Registry.CurrentUser.CreateSubKey(Key)){
            k.SetValue("DisplayName","Datara"); k.SetValue("DisplayVersion","1.0.3"); k.SetValue("DisplayIcon",App(root));
            k.SetValue("InstallLocation",root); k.SetValue("UninstallString","\""+Path.Combine(root,"Desinstalar Datara.exe")+"\"");
            k.SetValue("NoModify",1,RegistryValueKind.DWord);k.SetValue("NoRepair",1,RegistryValueKind.DWord);
            k.SetValue("EstimatedSize",110000,RegistryValueKind.DWord);k.SetValue("DesktopShortcut",desktop?1:0,RegistryValueKind.DWord);
        }
    }
    static string Registered() { using(var k=Registry.CurrentUser.OpenSubKey(Key)) return k==null?null:(string)k.GetValue("InstallLocation"); }
    static void Clean(string root,IEnumerable<string> names){
        var dirs=new HashSet<string>(StringComparer.OrdinalIgnoreCase);
        foreach(string n in names){
            string p=SafePath(root,n);
            if(File.Exists(p))File.Delete(p);
            for(string d=Path.GetDirectoryName(p);!String.Equals(d,root,StringComparison.OrdinalIgnoreCase);d=Path.GetDirectoryName(d)) dirs.Add(d);
        }
        foreach(string d in dirs.OrderByDescending(x=>x.Length)) if(Directory.Exists(d)&&!Directory.EnumerateFileSystemEntries(d).Any())Directory.Delete(d,false);
        if(Directory.Exists(root)&&!Directory.EnumerateFileSystemEntries(root).Any())Directory.Delete(root,false);
    }
#if UNINSTALL
    [STAThread] static void Main(string[] args){
        Application.EnableVisualStyles(); Application.SetCompatibleTextRenderingDefault(false);
        try{
            string root=Registered();
            if(String.IsNullOrEmpty(root))throw new IOException("Datara no est\u00e1 registrado para esta cuenta.");
            root=Path.GetFullPath(root).TrimEnd(Path.DirectorySeparatorChar);
            if(args.Length==0){
                if(!String.Equals(Path.GetDirectoryName(Self),root,StringComparison.OrdinalIgnoreCase))throw new IOException("Ejecute el desinstalador desde la instalaci\u00f3n registrada.");
                if(MessageBox.Show("¿Desinstalar Datara 1.0.3? Se conservar\u00e1n los documentos y archivos ajenos a la instalaci\u00f3n.","Datara",MessageBoxButtons.YesNo,MessageBoxIcon.Question)!=DialogResult.Yes)return;
                string temp=Path.Combine(Path.GetTempPath(),"Datara-uninstall-"+Guid.NewGuid().ToString("N")+".exe");
                File.Copy(Self,temp);
                Process.Start(new ProcessStartInfo(temp,"--remove "+Process.GetCurrentProcess().Id){UseShellExecute=false});
                return;
            }
            int parent;
            if(args.Length!=2||args[0]!="--remove"||!Int32.TryParse(args[1],out parent))throw new IOException("Argumento no v\u00e1lido.");
            try {using(var p=Process.GetProcessById(parent))p.WaitForExit(10000);}catch(ArgumentException){}
            // Refuse unsafe roots and redirected root directories.
            if(String.Equals(root,Path.GetPathRoot(root).TrimEnd(Path.DirectorySeparatorChar),StringComparison.OrdinalIgnoreCase)||!Directory.Exists(root)||(File.GetAttributes(root)&FileAttributes.ReparsePoint)!=0)throw new IOException("Ubicaci\u00f3n no v\u00e1lida.");
            Clean(root, Files().Concat(new[]{"Desinstalar Datara.exe"}));
            RemoveShortcut(Desktop,App(root));RemoveShortcut(StartMenu,App(root));
            Registry.CurrentUser.DeleteSubKeyTree(Key,false);
            MessageBox.Show("Datara se desinstal\u00f3. Los archivos personales se conservaron.","Datara",MessageBoxButtons.OK,MessageBoxIcon.Information);
        }catch(Exception ex){Alert("No se complet\u00f3 la desinstalaci\u00f3n. Cierre Datara e intente de nuevo. "+ex.Message);}
    }
#else
    static void Install(string root,bool desktop) {
        if(!Environment.Is64BitOperatingSystem)throw new IOException("Se requiere Windows x64.");
        if(Registered()!=null)throw new IOException("Datara ya est\u00e1 instalado para esta cuenta. Desinst\u00e1lelo primero.");
        root=Path.GetFullPath(root).TrimEnd(Path.DirectorySeparatorChar);
        if(String.Equals(root,Path.GetPathRoot(root).TrimEnd(Path.DirectorySeparatorChar),StringComparison.OrdinalIgnoreCase))throw new IOException("Seleccione una carpeta exclusiva para Datara.");
        if(Directory.Exists(root)&&Directory.EnumerateFileSystemEntries(root).Any())throw new IOException("La carpeta debe estar vac\u00eda o no existir.");
        for(string d=root;!String.IsNullOrEmpty(d);d=Path.GetDirectoryName(d)) if(Directory.Exists(d)&&(File.GetAttributes(d)&FileAttributes.ReparsePoint)!=0)throw new IOException("Seleccione una ruta sin v\u00ednculos de directorio.");
        if(File.Exists(StartMenu)||(desktop&&File.Exists(Desktop)))throw new IOException("Ya existe un acceso directo Datara. Ret\u00edrelo o elija no crear el acceso del escritorio.");
        Directory.CreateDirectory(root); var written=new List<string>();
        try{
            using(var stream=Resource("payload"))using(var zip=new ZipArchive(stream,ZipArchiveMode.Read)){
                foreach(var entry in zip.Entries){
                    if(String.IsNullOrEmpty(entry.Name))continue;
                    string dest=SafePath(root,entry.FullName);
                    Directory.CreateDirectory(Path.GetDirectoryName(dest));
                    written.Add(entry.FullName);
                    using(var input=entry.Open())using(var output=new FileStream(dest,FileMode.CreateNew,FileAccess.Write))input.CopyTo(output);
                }
            }
            string u=Path.Combine(root,"Desinstalar Datara.exe");written.Add("Desinstalar Datara.exe");
            using(var r=Resource("uninstaller"))using(var f=new FileStream(u,FileMode.CreateNew,FileAccess.Write))r.CopyTo(f);
            Shortcut(StartMenu,App(root));if(desktop)Shortcut(Desktop,App(root));
            Register(root,desktop);
        }catch{
            try{RemoveShortcut(Desktop,App(root));RemoveShortcut(StartMenu,App(root));Registry.CurrentUser.DeleteSubKeyTree(Key,false);Clean(root,written);}catch{}
            throw;
        }
    }
    [STAThread] static void Main(){
        Application.EnableVisualStyles();Application.SetCompatibleTextRenderingDefault(false);
        var form=new Form{Text="Instalaci\u00f3n de Datara 1.0.3",Size=new Size(590,340),StartPosition=FormStartPosition.CenterScreen,FormBorderStyle=FormBorderStyle.FixedDialog,MaximizeBox=false,MinimizeBox=false,Font=new Font("Segoe UI",10)};
        form.Icon=Icon.ExtractAssociatedIcon(Self);
        var title=new Label{Text="Instalar Datara 1.0.3",Font=new Font("Segoe UI",19,FontStyle.Bold),Location=new Point(24,20),AutoSize=true};
        var subtitle=new Label{Text="Procesamiento local de reportes ENU. Instalaci\u00f3n para esta cuenta.",Location=new Point(26,64),AutoSize=true};
        var label=new Label{Text="Carpeta de instalaci\u00f3n",Location=new Point(26,108),AutoSize=true};
        var path=new TextBox{Location=new Point(26,137),Width=421,Text=Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),"Programs","Datara")};
        var browse=new Button{Text="Examinar...",Location=new Point(454,135),Size=new Size(100,29)};
        browse.Click+=(s,e)=>{using(var dlg=new FolderBrowserDialog{Description="Seleccione la carpeta exclusiva de Datara",ShowNewFolderButton=true})if(dlg.ShowDialog()==DialogResult.OK)path.Text=dlg.SelectedPath;};
        var desktop=new CheckBox{Text="Crear acceso directo en el escritorio",Location=new Point(26,179),AutoSize=true,Checked=true};
        var run=new CheckBox{Text="Ejecutar Datara al finalizar",Location=new Point(26,210),AutoSize=true,Checked=true};
        var install=new Button{Text="Instalar",Location=new Point(354,251),Size=new Size(95,34)};
        var cancel=new Button{Text="Cancelar",Location=new Point(459,251),Size=new Size(95,34)};
        cancel.Click+=(s,e)=>form.Close();
        install.Click+=(s,e)=>{
            install.Enabled=false;cancel.Enabled=false;path.Enabled=false;browse.Enabled=false;desktop.Enabled=false;run.Enabled=false;
            form.UseWaitCursor=true;
            try{Install(path.Text,desktop.Checked);form.UseWaitCursor=false;MessageBox.Show("Datara 1.0.3 se instal\u00f3 correctamente.","Datara",MessageBoxButtons.OK,MessageBoxIcon.Information);if(run.Checked)Process.Start(new ProcessStartInfo(App(Path.GetFullPath(path.Text))){WorkingDirectory=Path.GetFullPath(path.Text),UseShellExecute=true});form.Close();}
            catch(Exception ex){form.UseWaitCursor=false;Alert(ex.Message);install.Enabled=true;cancel.Enabled=true;path.Enabled=true;browse.Enabled=true;desktop.Enabled=true;run.Enabled=true;}
        };
        form.Controls.AddRange(new Control[]{title,subtitle,label,path,browse,desktop,run,install,cancel});form.AcceptButton=install;form.CancelButton=cancel;
        Application.Run(form);
    }
#endif
}
