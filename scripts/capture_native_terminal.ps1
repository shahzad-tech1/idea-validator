$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type @'
using System;
using System.Runtime.InteropServices;
public static class EvidenceWindow {
 [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left,Top,Right,Bottom; }
 [DllImport("user32.dll", CharSet=CharSet.Unicode)] public static extern IntPtr FindWindow(string cls, string title);
 [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hwnd, out RECT rect);
 [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hwnd);
 [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hwnd, int command);
}
'@
$commandsPath = Join-Path $PSScriptRoot 'terminal_evidence_commands.ps1'
$terminal = Start-Process -FilePath 'conhost.exe' -ArgumentList @('powershell.exe','-NoProfile','-NoExit','-File',$commandsPath) -WindowStyle Normal -PassThru
try {
    $window = [IntPtr]::Zero
    for($attempt=0; $attempt -lt 20; $attempt++) {
        Start-Sleep -Milliseconds 500
        $window = [EvidenceWindow]::FindWindow($null, 'SCD Submission Verification')
        if($window -ne [IntPtr]::Zero) { break }
    }
    if($window -eq [IntPtr]::Zero) { throw 'Native terminal window not available for authentic capture' }
    Start-Sleep -Seconds 5
    [EvidenceWindow]::ShowWindow($window, 3) | Out-Null
    [EvidenceWindow]::SetForegroundWindow($window) | Out-Null
    Start-Sleep -Seconds 1
    $rectangle = New-Object EvidenceWindow+RECT
    [EvidenceWindow]::GetWindowRect($window, [ref]$rectangle) | Out-Null
    $bitmap = New-Object Drawing.Bitmap(($rectangle.Right-$rectangle.Left),($rectangle.Bottom-$rectangle.Top))
    $graphics = [Drawing.Graphics]::FromImage($bitmap)
    $graphics.CopyFromScreen($rectangle.Left,$rectangle.Top,0,0,$bitmap.Size)
    $path = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\docs\submission\final\screenshots\12-native-docker-terminal.png'))
    $bitmap.Save($path,[Drawing.Imaging.ImageFormat]::Png)
    $graphics.Dispose()
    $bitmap.Dispose()
    Write-Output $path
} finally {
    # Close only the console created for this capture.
    if(-not $terminal.HasExited) { Stop-Process -Id $terminal.Id -Force }
}
