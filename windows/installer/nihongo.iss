; Tạo file cài đặt Windows cho Nihongo N4 bằng Inno Setup.
; Chạy trong GitHub Actions: iscc /DMyVersion=1.0.N windows\installer\nihongo.iss
#ifndef MyVersion
  #define MyVersion "1.0.0"
#endif

[Setup]
AppId={{6B1E4C2A-8F3D-4E7B-9A51-2D9C0F7E3A11}
AppName=Nihongo N4
AppVersion={#MyVersion}
AppPublisher=Nihongo N4
DefaultDirName={userpf}\Nihongo N4
DefaultGroupName=Nihongo N4
DisableProgramGroupPage=yes
; Cài cho riêng người dùng, không cần quyền quản trị.
PrivilegesRequired=lowest
OutputDir=..\..\build\installer
OutputBaseFilename=nihongo-n4-setup
SetupIconFile=..\runner\resources\app_icon.ico
UninstallDisplayIcon={app}\nihongo_n4.exe
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "en"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Tạo biểu tượng trên màn hình Desktop"; GroupDescription: "Biểu tượng:"

[Files]
Source: "..\..\build\windows\x64\runner\Release\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\Nihongo N4"; Filename: "{app}\nihongo_n4.exe"
Name: "{group}\Gỡ cài đặt Nihongo N4"; Filename: "{uninstallexe}"
Name: "{userdesktop}\Nihongo N4"; Filename: "{app}\nihongo_n4.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\nihongo_n4.exe"; Description: "Mở Nihongo N4"; Flags: nowait postinstall skipifsilent
